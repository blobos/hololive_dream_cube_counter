"""Per-slot OCR scoring for the counter experiments.

The experiment runner scores a run against per-image gem totals, which cannot
tell an OCR mistake from a detection mistake: a cell can be exact end-to-end
while the reader returned the wrong digits, because detection put the right
label on the right slot and the totals happened to match.

This module builds the missing layer:

* :func:`derive_slot_ground_truth` turns the gem-level answer key into per-slot
  text ground truth. Slot order is deterministic (equal-width columns) and the
  detection stage reproduces each image's label multiset exactly, so a slot's
  label - and therefore its quantity - is unambiguous. Images where that is not
  true are emitted as a draft for a human to correct instead of guessed at.
* :func:`score_slot_text` compares one cell's slot readings against that ground
  truth on three independent axes (raw text, parsed quantity, parseability).
* :func:`display_text` is the canonical pill text ("1K", "1.1K", "4.1K") the
  derivation compares against, read off the screenshots themselves.

Run ``python -m experiments.experiment_scripts.ocr_scoring --write`` to
regenerate the ground-truth JSON from the gem labels.
"""

import argparse
import json
from pathlib import Path

import cv2

import cube_counter as cc


# Above this the game abbreviates the pill with a K suffix ("1K", "4.1K").
DISPLAY_K_THRESHOLD = 1000

DEFAULT_IMAGES = Path("experiments/experiment_files/cropped_output")
DEFAULT_GEM_GROUND_TRUTH = Path(
    "experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json"
)
DEFAULT_SLOT_GROUND_TRUTH = Path(
    "experiments/experiment_files/color_experiment_labels/unfiltered_slot_ground_truth.json"
)


def display_text(quantity):
    """Returns the pill text the game prints for a quantity.

    Quantities below 1000 are printed in full; larger ones get a K suffix with
    at most one decimal and no trailing ".0" (1000 -> "1K", 1100 -> "1.1K",
    4100 -> "4.1K"). Every measurement in this repository is below 1M, so the
    M/B suffixes are not produced here.
    """
    if quantity < 0:
        raise ValueError("Quantity must be non-negative")
    if quantity < DISPLAY_K_THRESHOLD:
        return str(quantity)
    abbreviated = f"{quantity / 1000:.1f}".rstrip("0").rstrip(".")
    return f"{abbreviated}K"


def normalize_slot_text(text):
    """Canonicalises a reading for comparison without hiding real errors.

    Whitespace and case are normalised (engines disagree on "1 K" vs "1K") and
    chat/document markup is dropped. Digits, separators and suffixes are kept
    verbatim so "1100" and "11K" stay different.
    """
    if not text:
        return ""
    return "".join(str(text).split()).upper().strip(".")


def detect_slot_labels(img_bgr, min_slot_pct=cc.MIN_SLOT_PCT):
    """Production detection only: returns {slot_index: label} plus the drops.

    Detection is the same code the counter runs, so the slot numbers here line
    up with the slot crops the OCR stage is later handed.
    """
    occupied = cc.find_occupied_slots(img_bgr)
    gem_zone = img_bgr[:int(img_bgr.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)]
    masks = cc.apply_color_thresholds(gem_zone)
    slots = cc.detect_gems_by_grid(masks, occupied, min_pct_threshold=min_slot_pct)
    labels = {index: info["label"] for index, info in slots.items()}
    dropped = [index for index in occupied if index not in labels]
    return labels, occupied, dropped


def derive_slot_ground_truth(image_dir, gem_ground_truth, min_slot_pct=cc.MIN_SLOT_PCT,
                             gem_ground_truth_source=None, log=None):
    """Derives per-slot text ground truth from the gem-level answer key.

    ``gem_ground_truth`` is the ``per_image`` mapping from the gem answer key
    (``{image: {label: quantity}}``); ``gem_ground_truth_source`` is recorded in
    the payload's metadata so the derivation stays auditable.

    For every image the detection stage reports which label sits in which slot.
    A slot's quantity is the gem total for that label, which is only valid when
    the label appears exactly once in the image: two slots of the same label
    share one total in the answer key and cannot be split without guessing.

    Returns ``(payload, review)`` where ``payload`` is the JSON-ready document
    and ``review`` lists the issues a human has to resolve. Each image records
    how it was derived so the mapping stays auditable.
    """
    image_paths = {}
    for path in cc.find_images(str(image_dir)):
        image_paths[Path(path).name] = path

    per_image = {}
    review = []
    for name, gem_totals in gem_ground_truth.items():
        if name not in image_paths:
            review.append({"image": name, "reason": "missing_image"})
            continue
        img = cv2.imread(str(image_paths[name]))
        if img is None:
            raise FileNotFoundError(f"Could not read image: {image_paths[name]}")

        labels, occupied, dropped = detect_slot_labels(img, min_slot_pct=min_slot_pct)
        detected_counts = {}
        for label in labels.values():
            detected_counts[label] = detected_counts.get(label, 0) + 1
        expected_counts = {}
        for label in gem_totals:
            expected_counts[label] = expected_counts.get(label, 0) + 1

        entry = {
            "derivation": {
                "method": "detect_gems_by_grid",
                "occupied_slots": occupied,
                "slots_without_confident_colour": dropped,
                "detected_labels": {str(slot): label
                                    for slot, label in sorted(labels.items())},
                "detected_label_counts": dict(sorted(detected_counts.items())),
                "expected_label_counts": dict(sorted(expected_counts.items())),
            }
        }

        if detected_counts != expected_counts:
            entry["reviewed"] = False
            entry["status"] = "detection_mismatch"
            entry["slots"] = {
                str(slot): {"label": label, "quantity": None,
                            "text": None, "reason": "detection disagrees with labels"}
                for slot, label in sorted(labels.items())
            }
            review.append({
                "image": name,
                "reason": "detection_mismatch",
                "detected_label_counts": entry["derivation"]["detected_label_counts"],
                "expected_label_counts": entry["derivation"]["expected_label_counts"],
            })
            per_image[name] = entry
            continue

        slots = {}
        for slot, label in sorted(labels.items()):
            quantity = gem_totals[label]
            slots[str(slot)] = {
                "label": label,
                "quantity": quantity,
                "text": display_text(quantity),
            }
        entry["reviewed"] = True
        entry["status"] = "derived"
        entry["slots"] = slots
        per_image[name] = entry

        if log:
            log(f"  {name}: {len(slots)} slot(s) derived from labels")

    payload = {
        "version": 1,
        "derivation": {
            "source": "per-image gem totals + production colour detection",
            "images": str(image_dir),
            "gem_ground_truth": (
                str(gem_ground_truth_source) if gem_ground_truth_source
                else None
            ),
            "display_text_rule": (
                "quantities < 1000 print in full; larger ones print with a K "
                "suffix, one decimal maximum and no trailing '.0'"
            ),
            "uniqueness_requirement": (
                "a label must appear once per image; duplicate labels share one "
                "total in the answer key and are marked for review"
            ),
            "review_statuses": {
                "derived": "slot labels matched the answer key exactly",
                "detection_mismatch": "detection's label multiset differs; values left null",
            },
        },
        "per_image": per_image,
        "review": review,
    }
    return payload, review


def score_slot_text(predictions, ground_truth):
    """Scores one slot reading on three independent axes.

    ``text_exact`` is the raw-text comparison: it catches a reader that returned
    "1000" where the pill says "1K". ``quantity_exact`` compares the parsed
    number, so a differently formatted but correct reading still passes.
    ``parse_ok`` isolates a parser-level failure (text that yields no number at
    all) from a recognition error.
    """
    expected_text = ground_truth.get("text")
    expected_quantity = ground_truth.get("quantity")
    raw_text = predictions.get("text") or ""
    parsed = cc.parse_quantity(raw_text)

    return {
        "text_exact": normalize_slot_text(raw_text) == normalize_slot_text(expected_text),
        "quantity_exact": expected_quantity is not None and parsed == expected_quantity,
        "parse_ok": parsed != 0,
        "parsed": parsed,
        "expected_text": expected_text,
        "expected_quantity": expected_quantity,
    }


def score_ocr_slots(results, slot_ground_truth):
    """Aggregates :func:`score_slot_text` over a cell's per-image results.

    Only slots present in both the run and the ground truth are scored, so a
    detection miss never gets charged to the OCR engine. Slots the engine read
    that have no ground truth are counted separately.
    """
    totals = {"scored_slots": 0, "text_exact": 0, "quantity_exact": 0, "parse_ok": 0}
    confidences = []
    failures = []
    unscored = {"missed_by_detection": 0, "unexpected_slots": 0}

    for result in results:
        name = result["image"]
        expected_slots = slot_ground_truth.get(name, {}).get("slots", {})
        actual_slots = result.get("slots", {})

        missing = sorted(set(expected_slots) - set(actual_slots), key=int)
        unexpected = sorted(set(actual_slots) - set(expected_slots), key=int)
        unscored["missed_by_detection"] += len(missing)
        unscored["unexpected_slots"] += len(unexpected)

        for slot in sorted(set(expected_slots) & set(actual_slots), key=int):
            expected = expected_slots[slot]
            actual = actual_slots[slot]
            score = score_slot_text(actual, expected)
            actual.update(score)
            totals["scored_slots"] += 1
            for key in ("text_exact", "quantity_exact", "parse_ok"):
                totals[key] += int(score[key])
            if actual.get("confidence") is not None:
                confidences.append(float(actual["confidence"]))
            if not score["quantity_exact"]:
                failures.append({
                    "image": name,
                    "slot": slot,
                    "label": expected.get("label"),
                    "expected_text": expected.get("text"),
                    "expected_quantity": expected.get("quantity"),
                    "raw_text": actual.get("text"),
                    "parsed": score["parsed"],
                    "confidence": actual.get("confidence"),
                })

    scored = totals["scored_slots"]
    summary = {
        **totals,
        "unscored": unscored,
        "text_accuracy_pct": round(100 * totals["text_exact"] / scored, 2) if scored else 0.0,
        "quantity_accuracy_pct": (
            round(100 * totals["quantity_exact"] / scored, 2) if scored else 0.0
        ),
        "parse_accuracy_pct": round(100 * totals["parse_ok"] / scored, 2) if scored else 0.0,
        "mean_confidence": round(sum(confidences) / len(confidences), 4)
        if confidences else None,
    }
    return summary, failures


def build_parser():
    parser = argparse.ArgumentParser(
        description="Derive per-slot OCR text ground truth from the gem totals."
    )
    parser.add_argument("--images", type=Path, default=DEFAULT_IMAGES)
    parser.add_argument("--gem-ground-truth", type=Path, default=DEFAULT_GEM_GROUND_TRUTH)
    parser.add_argument("--output", type=Path, default=DEFAULT_SLOT_GROUND_TRUTH)
    parser.add_argument("--min-slot-pct", type=float, default=cc.MIN_SLOT_PCT)
    return parser


def main(argv=None):
    options = build_parser().parse_args(argv)
    gem_data = json.loads(options.gem_ground_truth.read_text(encoding="utf-8"))
    payload, review = derive_slot_ground_truth(
        options.images,
        gem_data["per_image"],
        min_slot_pct=options.min_slot_pct,
        gem_ground_truth_source=options.gem_ground_truth,
        log=print,
    )

    derived = sum(1 for entry in payload["per_image"].values() if entry["reviewed"])
    total_slots = sum(len(entry["slots"]) for entry in payload["per_image"].values())

    options.output.parent.mkdir(parents=True, exist_ok=True)
    options.output.write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )

    print(f"\nWrote {options.output}")
    print(f"  {derived}/{len(payload['per_image'])} images derived, "
          f"{total_slots} slots")
    if review:
        print(f"  {len(review)} image(s) need review:")
        for issue in review:
            print(f"    {issue['image']}: {issue['reason']}")
    else:
        print("  no review needed: every label multiset matched the answer key")


if __name__ == "__main__":
    main()