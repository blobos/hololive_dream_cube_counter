"""Measure segmentation masks against the production HSV baseline.

Reports the HSV baseline alongside each candidate model: how often a mask is
produced, and for learned models, how often the resulting size agrees with the
shipped solidity rule.

Run it to regenerate the table::

    python -m experiments.experiment_scripts.run_segmentation_matrix \
        --images experiments/experiment_files/cropped_output \
        --output experiments/experiment_files/experiments/segmentation_matrix.json

The same model comparison accepts other labeled cohorts::

    # Yellow-filter captures: crop and pill-neutralize each image first.
    python -m experiments.experiment_scripts.run_segmentation_matrix \
        --images experiments/experiment_files/color_experiment_inputs/yellow_filter \
        --crop-mode fixed --color-normalization pill-neutral \
        --output experiments/experiment_files/experiments/segmentation_matrix_yellow.json

    # Alternate layouts: prepare one six-column strip per quantity-pill row.
    python -m experiments.experiment_scripts.run_segmentation_matrix \
        --images experiments/experiment_files/different_resolution/2048x921 \
        --crop-mode panel --row-aware \
        --output experiments/experiment_files/experiments/segmentation_matrix_phone.json
"""

import argparse
import json
from pathlib import Path

import cv2
import numpy as np

import cube_counter as cc
from experiments.experiment_scripts import row_counting
from experiments.experiment_scripts.color_normalization import normalize_from_pill_band
from experiments.experiment_scripts.run_counter_experiments import resolve_crop_box
from experiments.experiment_scripts import segmentation_gems as sg


DEFAULT_MODELS = ("fcn_resnet50", "deeplabv3_mobilenet_v3_large")


def hsv_gem_mask_for_slot(gem_zone, slot_index):
    """Returns the HSV mask the shipped detector would use for one slot.

    The production detector picks the *dominant* colour per slot, so the
    comparison must do the same rather than always using one fixed colour.
    """
    masks = cc.apply_color_thresholds(gem_zone)
    best_name, best_mask = None, None
    for colour, mask in masks.items():
        slot = cc._slot_slice(mask, slot_index)
        if best_mask is None or cv2.countNonZero(slot) > cv2.countNonZero(best_mask):
            best_name, best_mask = colour, slot
    return best_name, best_mask


def prepare_images(image_paths, crop_mode="none", row_aware=False,
                   color_normalization="none", crop_box=cc.CROP_BOX,
                   reference_size=(1920, 1080)):
    """Prepare comparable six-column strips from each input cohort."""
    if color_normalization not in {"none", "pill-neutral"}:
        raise ValueError(f"Unknown color normalization: {color_normalization}")
    if row_aware and color_normalization != "none":
        raise ValueError("Row-aware segmentation inputs require no color normalization")
    if row_aware and crop_mode not in {"panel", "fixed", "none"}:
        raise ValueError("Row-aware inputs require panel, fixed or none crop mode")

    prepared = []
    input_records = []
    for image_path in image_paths:
        path = Path(image_path)
        img = cv2.imread(str(path))
        if img is None:
            raise FileNotFoundError(f"Could not read image: {path}")

        if row_aware:
            analysis = row_counting._locate_items(
                img, cc.NUM_SLOTS, crop_mode, crop_box
            )
            strips = row_counting.build_row_strips(img, analysis)
            if not strips:
                raise ValueError(f"No item rows found in {path.name}")
            rows = []
            row_boxes = []
            for entry in strips:
                row = entry["row"]
                rows.append(row)
                row_boxes.append({
                    "row": row,
                    "box": list(entry["box"]),
                    "gem_box": list(entry["gem_box"]),
                })
                prepared.append({
                    "image": path.name,
                    "row": row,
                    "pixels": entry["strip"],
                })
            input_records.append({
                "image": path.name,
                "rows": rows,
                "row_boxes": row_boxes,
                "normalization": None,
            })
            continue

        box = resolve_crop_box(
            path, crop_mode, tuple(crop_box), tuple(reference_size)
        )
        if box is not None:
            left, top, right, bottom = box
            img = img[top:bottom, left:right]
        normalization = None
        if color_normalization == "pill-neutral":
            try:
                img, normalization = normalize_from_pill_band(img)
            except ValueError as exc:
                raise ValueError(
                    f"Could not normalize color in {path.name}: {exc}"
                ) from exc
        prepared.append({"image": path.name, "row": None, "pixels": img})
        input_records.append({
            "image": path.name,
            "rows": [None],
            "crop_box": list(box) if box is not None else None,
            "normalization": normalization,
        })
    return prepared, input_records


def evaluate_model(model_name, images, threshold=0.5):
    """Returns per-slot rows for one segmentation model."""
    rows = []
    for item in images:
        img = item["pixels"]

        occupied = cc.find_occupied_slots(img)
        if not occupied:
            continue

        gem_zone = img[:int(img.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)]
        for slot_index in occupied:
            colour, hsv_slot_mask = hsv_gem_mask_for_slot(gem_zone, slot_index)
            hsv_pixels = int(cv2.countNonZero(hsv_slot_mask)) if hsv_slot_mask is not None else 0

            if hsv_pixels == 0:
                # The orb (and any slot the colour detector cannot name) has no
                # HSV mask, so there is nothing to compare the learned mask with.
                continue

            hsv_size, hsv_solidity = cc.classify_size(hsv_slot_mask)

            mask, seconds = sg.foreground_mask(
                img[:, slot_index * (img.shape[1] // cc.NUM_SLOTS):
                    (slot_index + 1) * (img.shape[1] // cc.NUM_SLOTS)
                ][:int(img.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)],
                model_name,
                threshold=threshold,
            )
            mask = sg.largest_component(mask)
            learned_pixels = int(cv2.countNonZero(mask))

            row = {
                "image": item["image"],
                "row": item["row"],
                "slot": slot_index,
                "colour": colour,
                "hsv_pixels": hsv_pixels,
                "hsv_size": hsv_size,
                "hsv_solidity": hsv_solidity,
                "learned_pixels": learned_pixels,
                "seconds": round(seconds, 4),
            }
            if learned_pixels:
                learned_size, learned_solidity = cc.classify_size(mask)
                row["learned_size"] = learned_size
                row["learned_solidity"] = learned_solidity
                row["size_agrees"] = learned_size == hsv_size
            else:
                row["learned_size"] = None
                row["learned_solidity"] = None
                row["size_agrees"] = False
            rows.append(row)
    return rows


def evaluate_hsv_baseline(images):
    """Returns per-slot reference rows for the production HSV mask and sizing."""
    rows = []
    for item in images:
        img = item["pixels"]

        occupied = cc.find_occupied_slots(img)
        if not occupied:
            continue

        gem_zone = img[:int(img.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)]
        for slot_index in occupied:
            colour, mask = hsv_gem_mask_for_slot(gem_zone, slot_index)
            pixels = int(cv2.countNonZero(mask)) if mask is not None else 0
            if not pixels:
                continue

            size, solidity = cc.classify_size(mask)
            rows.append({
                "image": item["image"],
                "row": item["row"],
                "slot": slot_index,
                "colour": colour,
                "hsv_pixels": pixels,
                "hsv_size": size,
                "hsv_solidity": solidity,
                "learned_pixels": pixels,
                "learned_size": size,
                "learned_solidity": solidity,
                "size_agrees": True,
                "seconds": None,
            })
    return rows


def summarise(rows):
    if not rows:
        return {"slots": 0}
    produced = [r for r in rows if r["learned_pixels"]]
    agreements = [r for r in produced if r["size_agrees"]]
    timings = [r["seconds"] for r in rows if r["seconds"] is not None]
    return {
        "slots": len(rows),
        "slots_with_a_mask": len(produced),
        "slots_with_a_mask_pct": round(100 * len(produced) / len(rows), 1),
        "size_agreement": len(agreements),
        "size_agreement_pct": round(100 * len(agreements) / len(rows), 1),
        "mean_seconds": round(float(np.mean(timings)), 4) if timings else None,
    }


def build_report(images_dir, models=DEFAULT_MODELS, threshold=0.5, limit=0,
                 crop_mode="none", row_aware=False,
                 color_normalization="none", crop_box=cc.CROP_BOX,
                 reference_size=(1920, 1080)):
    image_paths = sorted(Path(path) for path in cc.find_images(str(images_dir)))
    if limit:
        image_paths = image_paths[:limit]

    images, input_records = prepare_images(
        image_paths,
        crop_mode=crop_mode,
        row_aware=row_aware,
        color_normalization=color_normalization,
        crop_box=crop_box,
        reference_size=reference_size,
    )
    baseline_rows = evaluate_hsv_baseline(images)
    results = {
        "production_hsv": {
            "summary": summarise(baseline_rows),
            "rows": baseline_rows,
        }
    }
    for model_name in models:
        rows = evaluate_model(model_name, images, threshold=threshold)
        results[model_name] = {"summary": summarise(rows), "rows": rows}
    return {
        "images_dir": str(images_dir),
        "input_processing": {
            "crop_mode": crop_mode,
            "row_aware": row_aware,
            "color_normalization": color_normalization,
            "crop_box": list(crop_box) if crop_mode == "fixed" else None,
            "reference_size": list(reference_size),
            "images": input_records,
        },
        "threshold": threshold,
        "models": results,
    }


def _print_report(report):
    print(f"images: {report['images_dir']}")
    print(f"foreground threshold: {report['threshold']}")
    print()
    print("| Model | Slots compared | Produced a mask | Size agrees with HSV | s/slot |")
    print("|---|---|---|---|---|")
    for model_name, data in report["models"].items():
        s = data["summary"]
        agreement = ("reference" if model_name == "production_hsv"
                     else f"{s['size_agreement']}/{s['slots']} "
                     f"({s['size_agreement_pct']}%)")
        seconds = "—" if s.get("mean_seconds") is None else str(s["mean_seconds"])
        print(f"| `{model_name}` | {s['slots']} | "
              f"{s['slots_with_a_mask']}/{s['slots']} ({s['slots_with_a_mask_pct']}%) | "
              f"{agreement} | {seconds} |")
    print("\nThe production HSV row is the reference; its size agreement is not a "
          "candidate-model score.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Compare pretrained segmentation masks with the HSV masks."
    )
    parser.add_argument("--images",
                        default="experiments/experiment_files/cropped_output")
    parser.add_argument("--models", nargs="*", default=list(DEFAULT_MODELS))
    parser.add_argument("--threshold", type=float, default=0.5)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--crop-mode", choices=("none", "fixed", "panel"),
                        default="none")
    parser.add_argument("--row-aware", action="store_true")
    parser.add_argument("--color-normalization",
                        choices=("none", "pill-neutral"), default="none")
    parser.add_argument("--crop-box", nargs=4, type=int, default=cc.CROP_BOX)
    parser.add_argument("--reference-size", nargs=2, type=int,
                        default=(1920, 1080))
    parser.add_argument("--output")
    args = parser.parse_args(argv)
    if args.row_aware and args.color_normalization != "none":
        parser.error("--row-aware cannot be combined with color normalization")

    report = build_report(args.images, models=tuple(args.models),
                          threshold=args.threshold, limit=args.limit,
                          crop_mode=args.crop_mode, row_aware=args.row_aware,
                          color_normalization=args.color_normalization,
                          crop_box=tuple(args.crop_box),
                          reference_size=tuple(args.reference_size))
    if args.output:
        Path(args.output).write_text(json.dumps(report, indent=1) + "\n")
        print(f"wrote {args.output}\n")
    _print_report(report)
    return report


if __name__ == "__main__":
    main()