"""Stage-by-stage pictures of the segmentation-matrix experiments.

This is the segmentation counterpart of ``debug_one.py`` and is deliberately
separate from it and from the OCR/compute-profile tooling. It reuses the
matrix's models, adapters and geometry unchanged:

* ``run_segmentation_matrix.prepare_images`` for the crop, pill-neutral
  normalization and per-row strips;
* ``run_segmentation_matrix.hsv_gem_mask_for_slot`` for the existing HSV mask;
* ``segmentation_gems.slot_gem_tile`` / ``foreground_mask`` /
  ``largest_component`` for the learned mask;
* ``cube_counter.classify_size`` for the downstream small/big decision.

Nothing about inference is re-implemented here. The tool only selects samples
from the recorded reports, replays those exact inputs, and draws the stages the
matrix actually runs.

Run it for every existing model/cohort combination::

    python -m experiments.experiment_scripts.debug_segmentation

Output::

    experiments/experiment_files/debug_segmentation/
        manifest.json
        failures.md                   # selected failures + every failure name
        <model>/<cohort>/fail/<sample>/
            01_input.png ... 07_overlay.png
            08_contact_sheet.png
            contact_sheet.png        # row-aware: all row sheets stacked
            row0/  row1/  ...        # one folder per processed row
        <model>/<cohort>/correct/<sample>/

Selection policy: one recorded failure plus one correct sample when the model
has both; otherwise two failures (worst and closest-to-correct) or two correct
samples. Pass ``--all-failures`` to draw every failing image instead (no
correct samples). A sample counts as correct only when every compared slot
produced a postprocessed mask whose size agrees with the HSV baseline. The
recorded reports have no such image for either learned model in any cohort, so
every learned-model sample lands under ``fail/``; ``production_hsv`` is all
correct and lands under ``correct/``.
"""

import argparse
from collections import defaultdict
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import cube_counter as cc
from experiments.experiment_scripts import run_segmentation_matrix as matrix
from experiments.experiment_scripts import segmentation_gems as sg


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_REPORTS_DIR = ROOT / "experiments/experiment_files/experiments"
DEFAULT_OUTPUT_DIR = ROOT / "experiments/experiment_files/debug_segmentation"
MANIFEST_NAME = "manifest.json"
FAILURES_NAME = "failures.md"

# The four cohorts and the report that records their exact input processing.
COHORTS = (
    ("unfiltered", "segmentation_matrix.json"),
    ("yellow_filter", "segmentation_matrix_yellow.json"),
    ("phone", "segmentation_matrix_phone.json"),
    ("dual_row", "segmentation_matrix_dual_row.json"),
)

STAGE_FILENAMES = (
    "01_input.png",
    "02_hsv_masks.png",
    "03_model_output.png",
    "04_postprocessed_mask.png",
    "05_regions.png",
    "06_labels.png",
    "07_overlay.png",
    "08_contact_sheet.png",
)

SELECTION_POLICY = (
    "one recorded failure plus one correct sample when available; otherwise "
    "two failures (worst and closest-to-correct) or two correct samples"
)
CORRECT_DEFINITION = (
    "an image is correct for a model when every compared slot produced a "
    "non-empty postprocessed mask and its learned size agrees with the HSV "
    "baseline; occupancy-only slots without an HSV mask are skipped, as in "
    "run_segmentation_matrix.evaluate_model"
)
ALL_FAILURES_POLICY = "every image whose recorded rows do not all agree with HSV"
CATEGORY_DIRS = {"failure": "fail", "correct": "correct"}

FONT_CANDIDATES = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
)

BAR_BG = (34, 37, 49)
BAR_FG = (240, 240, 245)


def _font(size):
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def _to_pil(img):
    """cv2 BGR (or grayscale) -> PIL."""
    if img.ndim == 2:
        return Image.fromarray(img)
    return Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))


def _bar(text, width, height=24, size=13):
    img = Image.new("RGB", (max(width, 8), height), BAR_BG)
    ImageDraw.Draw(img).text(
        (7, max(2, (height - size) // 2 - 2)), text, font=_font(size), fill=BAR_FG
    )
    return img


def _stack(parts, gap=6, bg=(246, 246, 250)):
    width = max(part.width for part in parts)
    height = sum(part.height for part in parts) + gap * (len(parts) - 1)
    out = Image.new("RGB", (width, height), bg)
    y = 0
    for part in parts:
        out.paste(part, (0, y))
        y += part.height + gap
    return out


def _grid(parts, cols=2, gap=6, bg=(246, 246, 250)):
    rows = [parts[i:i + cols] for i in range(0, len(parts), cols)]
    col_w = [
        max((row[c].width for row in rows if len(row) > c), default=0)
        for c in range(cols)
    ]
    row_h = [max(part.height for part in row) for row in rows]
    out = Image.new(
        "RGB",
        (sum(col_w) + gap * (cols - 1), sum(row_h) + gap * (len(rows) - 1)),
        bg,
    )
    y = 0
    for row, height in zip(rows, row_h):
        x = 0
        for col, part in enumerate(row):
            out.paste(part, (x, y))
            x += col_w[col] + gap
        y += height + gap
    return out


def _border(img, colour=(120, 120, 135)):
    out = img.copy()
    ImageDraw.Draw(out).rectangle(
        [0, 0, out.width - 1, out.height - 1], outline=colour, width=1
    )
    return out


def _save(img, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(img, Image.Image):
        img.save(path)
    else:
        cv2.imwrite(str(path), img)
    return path


def _display_path(path):
    path = Path(path).resolve()
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def _resolve_path(value):
    path = Path(value)
    return path if path.is_absolute() else ROOT / path


PROCESSING_KEYS = (
    "crop_mode",
    "row_aware",
    "color_normalization",
    "crop_box",
    "reference_size",
)


def _processing_summary(processing):
    """The recorded input configuration, without the per-image report records."""
    return {
        key: processing.get(key) for key in PROCESSING_KEYS
        if key in processing
    }


# =============================================================================
# RECORDED RESULTS -> WHICH SAMPLES TO DRAW
# =============================================================================

def load_cohorts(reports_dir=DEFAULT_REPORTS_DIR, cohorts=None, models=None,
                 cohort_files=None):
    """Reads the existing reports so no input processing is re-invented."""
    cohort_files = tuple(cohort_files or COHORTS)
    if cohorts:
        unknown = set(cohorts) - {name for name, _ in cohort_files}
        if unknown:
            raise ValueError(f"Unknown cohorts: {sorted(unknown)}")

    selected = []
    for name, filename in cohort_files:
        if cohorts and name not in cohorts:
            continue
        report_path = Path(reports_dir) / filename
        if not report_path.exists():
            raise FileNotFoundError(f"Segmentation report not found: {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))

        available = list(report["models"])
        chosen = list(models) if models else available
        missing = [model for model in chosen if model not in available]
        if missing:
            raise ValueError(
                f"{filename} has no recorded results for: {missing}"
            )

        selected.append({
            "name": name,
            "report_path": report_path,
            "report": report,
            "images_dir": report["images_dir"],
            "images_path": _resolve_path(report["images_dir"]),
            "input_processing": report["input_processing"],
            "threshold": float(report.get("threshold", 0.5)),
            "models": chosen,
        })

    if not selected:
        raise ValueError("No cohorts selected")
    return selected


def image_scores(rows):
    """Groups recorded per-slot rows into one pass/fail score per image.

    A slot passes only when the model produced a mask and its size agrees with
    the HSV baseline. Rows are exactly the recorded matrix rows, so an occupied
    slot that was skipped for having no HSV mask never appears here.
    """
    scores = {}
    for row in rows:
        score = scores.setdefault(row["image"], {
            "compared_slots": 0,
            "produced_masks": 0,
            "agreeing_slots": 0,
        })
        score["compared_slots"] += 1
        score["produced_masks"] += int(bool(row.get("learned_pixels")))
        score["agreeing_slots"] += int(bool(row.get("size_agrees")))

    for score in scores.values():
        score["failed_slots"] = (
            score["compared_slots"] - score["agreeing_slots"]
        )
        score["correct"] = (
            score["compared_slots"] > 0 and score["failed_slots"] == 0
        )
    return scores


def _ranked(scores, want_correct):
    candidates = [
        (name, score) for name, score in scores.items()
        if bool(score["correct"]) == want_correct
    ]

    def key(item):
        name, score = item
        compared = max(score["compared_slots"], 1)
        if want_correct:
            return (
                -score["agreeing_slots"] / compared,
                -score["compared_slots"],
                name,
            )
        return (
            -score["failed_slots"] / compared,
            -score["failed_slots"],
            name,
        )

    return [
        {
            "image": name,
            "category": "correct" if want_correct else "failure",
            **score,
        }
        for name, score in sorted(candidates, key=key)
    ]


def failure_samples(scores):
    """Returns every failed image, worst first, for ``--all-failures``."""
    return _ranked(scores, want_correct=False)


def select_samples(scores, count=2):
    """Picks the requested samples using the recorded pass/fail categories.

    Preference order: failure + correct, two failures (worst first and the
    closest-to-correct last), two correct. Selection is deterministic; a
    single available image is returned once rather than duplicated.
    """
    failures = _ranked(scores, want_correct=False)
    correct = _ranked(scores, want_correct=True)

    chosen = []
    if failures and correct:
        chosen = [failures[0], correct[0]]
    elif failures:
        chosen = failures[:1]
        if len(failures) > 1 and count > 1:
            chosen.append(failures[-1])
    elif correct:
        chosen = correct[:count]

    for pool in (correct, failures):
        for candidate in pool:
            if len(chosen) >= count:
                break
            if candidate not in chosen:
                chosen.append(candidate)
    return chosen[:max(count, 1)]

# =============================================================================
# REPLAY ONE PREPARED STRIP THROUGH THE MATRIX'S OWN ADAPTERS
# =============================================================================

def _gem_zone(item):
    img = item["pixels"]
    return img[:int(img.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)]


def analyse_entry(model_name, item, threshold=0.5, num_slots=cc.NUM_SLOTS):
    """Returns one dict per slot, using only the matrix's inference calls.

    For learned models this is the same sequence as
    ``run_segmentation_matrix.evaluate_model``: find occupied slots, build the
    dominant HSV mask, skip slots the HSV detector cannot name, then call
    ``foreground_mask`` on ``slot_gem_tile`` and postprocess with
    ``largest_component``. ``production_hsv`` uses the HSV mask as its final
    mask, because that is exactly what the baseline does.
    """
    img = item["pixels"]
    gem_zone = _gem_zone(item)
    occupied = cc.find_occupied_slots(img, num_slots=num_slots)
    analyses = []

    for slot_index in range(num_slots):
        entry = {
            "slot": slot_index,
            "occupied": slot_index in occupied,
            "status": "empty",
        }
        if slot_index not in occupied:
            analyses.append(entry)
            continue

        colour, hsv_slot = matrix.hsv_gem_mask_for_slot(gem_zone, slot_index)
        hsv_pixels = (
            int(cv2.countNonZero(hsv_slot)) if hsv_slot is not None else 0
        )
        entry.update({
            "colour": colour,
            "hsv_mask": hsv_slot,
            "hsv_pixels": hsv_pixels,
        })
        if hsv_pixels == 0:
            # The orb (and any slot the colour detector cannot name) has no
            # HSV mask; the matrix skips it and so do we.
            entry.update({
                "hsv_size": None,
                "hsv_solidity": None,
                "learned_pixels": None,
                "learned_size": None,
                "learned_solidity": None,
                "agrees": False,
                "status": "skipped (no HSV mask)",
            })
            analyses.append(entry)
            continue

        hsv_size, hsv_solidity = cc.classify_size(hsv_slot)
        entry.update({
            "hsv_size": hsv_size,
            "hsv_solidity": hsv_solidity,
        })

        if model_name == "production_hsv":
            entry.update({
                "raw_mask": hsv_slot,
                "post_mask": hsv_slot,
                "learned_pixels": hsv_pixels,
                "learned_size": hsv_size,
                "learned_solidity": hsv_solidity,
                "agrees": True,
                "seconds": None,
                "status": "ok",
            })
            analyses.append(entry)
            continue

        tile = sg.slot_gem_tile(img, slot_index, num_slots=num_slots)
        raw_mask, seconds = sg.foreground_mask(
            tile, model_name, threshold=threshold
        )
        post_mask = sg.largest_component(raw_mask)
        learned_pixels = int(cv2.countNonZero(post_mask))
        entry.update({
            "raw_mask": raw_mask,
            "post_mask": post_mask,
            "learned_pixels": learned_pixels,
            "seconds": round(seconds, 4),
        })
        if learned_pixels:
            learned_size, learned_solidity = cc.classify_size(post_mask)
            entry.update({
                "learned_size": learned_size,
                "learned_solidity": learned_solidity,
                "agrees": learned_size == hsv_size,
                "status": (
                    "ok" if learned_size == hsv_size else "disagree"
                ),
            })
        else:
            entry.update({
                "learned_size": None,
                "learned_solidity": None,
                "agrees": False,
                "status": "no mask",
            })
        analyses.append(entry)

    return analyses

# =============================================================================
# DRAW THE STAGES THE MATRIX ACTUALLY RUNS
# =============================================================================

def _resize(img, factor):
    if factor == 1.0:
        return img
    interpolation = cv2.INTER_AREA if factor < 1 else cv2.INTER_NEAREST
    return cv2.resize(img, None, fx=factor, fy=factor,
                      interpolation=interpolation)


def _mask_canvas(analyses, shape, key):
    """Puts per-slot masks back into their equal-width columns."""
    canvas = np.zeros(shape[:2], dtype=np.uint8)
    slot_width = shape[1] // cc.NUM_SLOTS
    for entry in analyses:
        mask = entry.get(key)
        if mask is None:
            continue
        x0 = entry["slot"] * slot_width
        x1 = min(x0 + mask.shape[1], canvas.shape[1])
        y1 = min(mask.shape[0], canvas.shape[0])
        canvas[:y1, x0:x1] = mask[:y1, :x1 - x0]
    return canvas


def _mask_panel(mask):
    if mask is None:
        mask = np.zeros((40, 160), dtype=np.uint8)
    rgb = np.dstack([mask, mask, mask])
    img = Image.fromarray(rgb)
    if not mask.any():
        ImageDraw.Draw(img).text(
            (8, 8), "no foreground pixels", font=_font(12), fill=(150, 150, 162)
        )
    return _border(img)


def _binary_panel(mask, factor=0.7):
    return _mask_panel(_resize(mask, factor))


def _stage_input(item, analyses):
    img = item["pixels"].copy()
    height, width = img.shape[:2]
    slot_width = width // cc.NUM_SLOTS
    gem_bottom = int(height * cc.GEM_ZONE_BOTTOM_FRAC)

    for index in range(cc.NUM_SLOTS + 1):
        x = min(index * slot_width, width - 1)
        cv2.line(img, (x, 0), (x, height - 1), (120, 120, 135), 1)
    cv2.line(img, (0, gem_bottom), (width - 1, gem_bottom), (60, 200, 120), 2)

    for entry in analyses:
        if not entry["occupied"]:
            continue
        x0 = entry["slot"] * slot_width
        x1 = min(x0 + slot_width - 1, width - 1)
        cv2.rectangle(img, (x0, 0), (x1, max(gem_bottom - 1, 1)),
                      (60, 200, 120), 2)
        text = str(entry["slot"])
        cv2.putText(img, text, (x0 + 5, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.55,
                    (20, 20, 20), 3, cv2.LINE_AA)
        cv2.putText(img, text, (x0 + 5, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.55,
                    (245, 245, 245), 1, cv2.LINE_AA)

    return _to_pil(img)


def _stage_hsv_masks(item, factor=0.5):
    gem_zone = _gem_zone(item)
    masks = cc.apply_color_thresholds(gem_zone)
    panels = []
    for name in ("blue", "green", "yellow", "red"):
        mask = masks.get(name)
        if mask is None:
            mask = np.zeros(gem_zone.shape[:2], dtype=np.uint8)
        panels.append(_stack([
            _bar(f"{name}: {cv2.countNonZero(mask)} px",
                 max(int(gem_zone.shape[1] * factor), 200)),
            _binary_panel(mask, factor=factor),
        ], gap=0))
    return _grid(panels, cols=2)


def _stage_mask(mask, factor=0.7):
    return _binary_panel(mask, factor=factor)


def _stage_regions(item, analyses, factor=0.7):
    gem_zone = _gem_zone(item)
    canvas = _mask_canvas(analyses, gem_zone.shape, "post_mask")
    base = (gem_zone.astype(np.float32) * 0.35).astype(np.uint8)
    count, _labels, stats, _centroids = cv2.connectedComponentsWithStats(
        canvas, 8
    )
    for index in range(1, count):
        x, y, w, h, area = stats[index]
        cv2.rectangle(base, (x, y), (x + w - 1, y + h - 1),
                      (255, 170, 60), 2)
        text = f"{int(area)} px"
        cv2.putText(base, text, (x + 2, max(y + 12, 12)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, (20, 20, 20), 3,
                    cv2.LINE_AA)
        cv2.putText(base, text, (x + 2, max(y + 12, 12)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 230, 180), 1,
                    cv2.LINE_AA)
    if count <= 1:
        blank = Image.new(
            "RGB",
            (max(int(canvas.shape[1] * factor), 1),
             max(int(canvas.shape[0] * factor), 1)),
            (0, 0, 0),
        )
        ImageDraw.Draw(blank).text(
            (8, 8), "no connected components", font=_font(12),
            fill=(255, 170, 60),
        )
        return _border(blank)
    return _to_pil(_resize(base, factor))


LABEL_COLUMNS = (52, 80, 100, 90, 140, 90, 120, 70, 180)


def _table(rows, columns, row_height=24):
    width, height = sum(columns), row_height * len(rows) + 2
    img = Image.new("RGB", (width, height), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    text_font = _font(13)
    for r, row in enumerate(rows):
        y = r * row_height
        if r == 0:
            draw.rectangle([0, 0, width - 1, row_height - 1], fill=(40, 44, 58))
        x = 0
        for c, text in enumerate(row):
            draw.text(
                (x + 7, y + 5), str(text), font=text_font,
                fill=(240, 240, 245) if r == 0 else (25, 25, 32),
            )
            x += columns[c]
        draw.line([(0, y + row_height - 1), (width, y + row_height - 1)],
                  fill=(225, 225, 232))
    return _border(img)


def _stage_labels(analyses):
    rows = [("slot", "occupied", "colour", "HSV px", "HSV label",
             "model px", "model label", "agrees", "status")]
    for entry in analyses:
        slot = str(entry["slot"])
        if not entry["occupied"]:
            rows.append((slot, "no", "-", "-", "-", "-", "-", "-", "empty"))
            continue

        skipped = entry["status"].startswith("skipped")
        hsv_label = f"{entry.get('colour') or '?'} {entry.get('hsv_size') or '-'}"
        if skipped:
            model_pixels, model_label = "-", "not run"
        else:
            learned_pixels = entry.get("learned_pixels")
            model_pixels = "-" if learned_pixels is None else str(learned_pixels)
            model_label = entry.get("learned_size") or "no mask"
        rows.append((
            slot,
            "yes",
            entry.get("colour") or "?",
            str(entry.get("hsv_pixels") or 0),
            hsv_label,
            model_pixels,
            model_label,
            "yes" if entry.get("agrees") else "no",
            entry["status"],
        ))
    return _table(rows, LABEL_COLUMNS)


def _shifted_contours(mask, x_offset):
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL,
                                   cv2.CHAIN_APPROX_SIMPLE)
    shift = np.array([[x_offset, 0]], dtype=np.int32)
    return [contour + shift for contour in contours]


def _stage_overlay(item, analyses):
    img = item["pixels"].copy()
    height, width = img.shape[:2]
    slot_width = width // cc.NUM_SLOTS

    for entry in analyses:
        x0 = entry["slot"] * slot_width
        hsv_mask = entry.get("hsv_mask")
        if hsv_mask is not None and entry.get("hsv_pixels"):
            cv2.drawContours(img, _shifted_contours(hsv_mask, x0), -1,
                             (60, 200, 120), 2)
        post_mask = entry.get("post_mask")
        if post_mask is not None and entry.get("learned_pixels"):
            cv2.drawContours(img, _shifted_contours(post_mask, x0), -1,
                             (200, 60, 200), 2)

        if entry["status"] == "empty":
            continue
        text = (
            f"{entry['slot']}: {entry.get('colour') or '?'} "
            f"{entry.get('hsv_size') or '-'} -> "
            f"{entry.get('learned_size') or 'none'}"
        )
        origin = (x0 + 4, max(height - 8, 12))
        cv2.putText(img, text, origin, cv2.FONT_HERSHEY_SIMPLEX, 0.45,
                    (15, 15, 15), 3, cv2.LINE_AA)
        cv2.putText(img, text, origin, cv2.FONT_HERSHEY_SIMPLEX, 0.45,
                    (245, 245, 245), 1, cv2.LINE_AA)

    return _to_pil(img)


def stage_images(model_name, item, analyses):
    """Returns (filename, title, PIL image) for the stages the matrix runs."""
    gem_shape = _gem_zone(item).shape
    raw_mask = _mask_canvas(analyses, gem_shape, "raw_mask")
    post_mask = _mask_canvas(analyses, gem_shape, "post_mask")
    hsv_baseline = model_name == "production_hsv"

    return [
        ("01_input.png",
         "1. input / crop (prepared strip, slot grid, gem zone)",
         _stage_input(item, analyses)),
        ("02_hsv_masks.png",
         "2. HSV colour masks (existing algorithm)",
         _stage_hsv_masks(item)),
        ("03_model_output.png",
         ("3. mask source: dominant HSV mask" if hsv_baseline
          else "3. model output: foreground before postprocessing"),
         _stage_mask(raw_mask)),
        ("04_postprocessed_mask.png",
         ("4. postprocessed mask: none (HSV mask is final)" if hsv_baseline
          else "4. postprocessed mask: largest component per slot"),
         _stage_mask(post_mask)),
        ("05_regions.png",
         "5. detected regions (connected components of the final mask)",
         _stage_regions(item, analyses)),
        ("06_labels.png",
         "6. final labels (HSV baseline vs model)",
         _stage_labels(analyses)),
        ("07_overlay.png",
         "7. overlay (HSV green, model magenta)",
         _stage_overlay(item, analyses)),
    ]


def write_stages(out_dir, model_name, item, analyses):
    """Writes 01..07 plus the stacked contact sheet for one strip/row."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    panels = []
    for filename, title, image in stage_images(model_name, item, analyses):
        _save(image, out_dir / filename)
        panels.append(_stack([_bar(title, image.width), image], gap=0))
    sheet = _stack(panels, gap=10)
    _save(sheet, out_dir / "08_contact_sheet.png")
    return sheet


# =============================================================================
# SAMPLE / MANIFEST DRIVER
# =============================================================================

def write_sample(model_name, image, entries, out_dir, threshold=0.5):
    """Writes one selected sample; row-aware samples get row subfolders."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    row_entries = [entry for entry in entries if entry.get("row") is not None]

    if not row_entries:
        if not entries:
            raise ValueError(f"No prepared strip for {image}")
        analyses = analyse_entry(model_name, entries[0], threshold=threshold)
        write_stages(out_dir, model_name, entries[0], analyses)
        return {
            "image": image,
            "output_dir": _display_path(out_dir),
            "rows": [{"row": None, "output_dir": _display_path(out_dir)}],
        }

    row_records, row_parts = [], []
    for entry in entries:
        row_dir = out_dir / f"row{entry['row']}"
        analyses = analyse_entry(model_name, entry, threshold=threshold)
        sheet = write_stages(row_dir, model_name, entry, analyses)
        row_parts.append(_stack([
            _bar(f"row {entry['row']}", sheet.width), sheet,
        ], gap=0))
        row_records.append({
            "row": entry["row"],
            "output_dir": _display_path(row_dir),
        })

    _save(_stack(row_parts, gap=12), out_dir / "contact_sheet.png")
    return {
        "image": image,
        "output_dir": _display_path(out_dir),
        "rows": row_records,
    }


def build_manifest(cohorts=None, models=None, reports_dir=DEFAULT_REPORTS_DIR,
                   output_dir=DEFAULT_OUTPUT_DIR, sample_limit=2,
                   cohort_files=None, all_failures=False):
    """Selects samples per model/cohort, writes their stages, and records them."""
    configs = load_cohorts(
        reports_dir=reports_dir, cohorts=cohorts, models=models,
        cohort_files=cohort_files,
    )
    root = Path(output_dir)
    outputs = []

    for config in configs:
        processing = config["input_processing"]
        for model_name in config["models"]:
            scores = image_scores(config["report"]["models"][model_name]["rows"])
            selected = (
                failure_samples(scores) if all_failures
                else select_samples(scores, count=sample_limit)
            )
            failure_images = sorted(
                name for name, score in scores.items() if not score["correct"]
            )
            correct_images = sorted(
                name for name, score in scores.items() if score["correct"]
            )
            image_paths = [
                config["images_path"] / choice["image"] for choice in selected
            ]
            prepared, _records = matrix.prepare_images(
                image_paths,
                crop_mode=processing["crop_mode"],
                row_aware=processing["row_aware"],
                color_normalization=processing["color_normalization"],
                crop_box=tuple(processing.get("crop_box") or cc.CROP_BOX),
                reference_size=tuple(
                    processing.get("reference_size") or (1920, 1080)
                ),
            )
            by_image = defaultdict(list)
            for entry in prepared:
                by_image[entry["image"]].append(entry)

            samples = []
            for choice in selected:
                entries = by_image.get(choice["image"], [])
                if not entries:
                    raise ValueError(
                        f"Prepared no strip for {config['name']}/"
                        f"{choice['image']}"
                    )
                sample_dir = (
                    root / model_name / config["name"]
                    / CATEGORY_DIRS[choice["category"]]
                    / Path(choice["image"]).stem
                )
                record = write_sample(
                    model_name, choice["image"], entries, sample_dir,
                    threshold=config["threshold"],
                )
                record.update({
                    key: choice[key] for key in (
                        "category", "correct", "compared_slots",
                        "produced_masks", "agreeing_slots", "failed_slots",
                    )
                })
                samples.append(record)

            outputs.append({
                "model": model_name,
                "cohort": config["name"],
                "report": _display_path(config["report_path"]),
                "images_dir": config["images_dir"],
                "input_processing": _processing_summary(processing),
                "threshold": config["threshold"],
                "image_counts": {
                    "total": len(scores),
                    "failure": len(failure_images),
                    "correct": len(correct_images),
                },
                "failure_images": failure_images,
                "correct_images": correct_images,
                "correct_sample_available": bool(correct_images),
                "samples": samples,
            })

    manifest = {
        "selection_policy": (
            ALL_FAILURES_POLICY if all_failures else SELECTION_POLICY
        ),
        "correct_sample_definition": CORRECT_DEFINITION,
        "output_root": _display_path(root),
        "failures_markdown": _display_path(root / FAILURES_NAME),
        "cohorts": [
            {
                "name": config["name"],
                "report": _display_path(config["report_path"]),
                "images_dir": config["images_dir"],
                "input_processing": _processing_summary(
                    config["input_processing"]
                ),
            }
            for config in configs
        ],
        "outputs": outputs,
    }

    root.mkdir(parents=True, exist_ok=True)
    (root / MANIFEST_NAME).write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    (root / FAILURES_NAME).write_text(
        failure_markdown(manifest), encoding="utf-8"
    )
    return manifest


def failure_markdown(manifest):
    """Builds the human-readable failure report written beside the manifest."""
    lines = [
        "# Segmentation failure cases",
        "",
        "A failure is an image where at least one compared slot failed: the "
        "model produced no mask, or its small/big size disagreed with the HSV "
        "baseline. Slots without an HSV mask are skipped, not counted.",
        "",
        "Every failure image name is also in `manifest.json` under the "
        "`failure_images` field for its model/cohort.",
        "",
        "## Selected failure visualizations",
        "",
        "| Model | Cohort | Failure image | Agreeing slots | Debug output |",
        "|---|---|---|---:|---|",
    ]
    selected = 0
    for output in manifest["outputs"]:
        for sample in output["samples"]:
            if sample["category"] != "failure":
                continue
            selected += 1
            lines.append(
                f"| `{output['model']}` | {output['cohort']} | "
                f"`{sample['image']}` | "
                f"{sample['agreeing_slots']}/{sample['compared_slots']} | "
                f"`{sample['output_dir']}` |"
            )
    if not selected:
        lines.append("| - | - | - | - | - |")

    lines += ["", "## Every recorded failure", ""]
    for output in manifest["outputs"]:
        counts = output["image_counts"]
        lines.append(f"### `{output['model']}` / {output['cohort']}")
        lines.append("")
        lines.append(
            f"{counts['failure']} of {counts['total']} images fail; "
            f"{counts['correct']} correct."
        )
        lines.append("")
        if output["failure_images"]:
            lines.extend(f"- `{name}`" for name in output["failure_images"])
        else:
            lines.append("- none")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _print_manifest(manifest):
    print("| Model | Cohort | Category | Sample | Slots | Agree |")
    print("|---|---|---|---|---:|---:|")
    for output in manifest["outputs"]:
        for sample in output["samples"]:
            print(
                f"| `{output['model']}` | {output['cohort']} | "
                f"{sample['category']} | {sample['image']} | "
                f"{sample['compared_slots']} | "
                f"{sample['agreeing_slots']}/{sample['compared_slots']} |"
            )
    print()
    print(f"manifest: {manifest['output_root']}/{MANIFEST_NAME}")
    print(f"failures: {manifest['failures_markdown']}")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Visualise the stages of the segmentation-matrix experiment."
    )
    parser.add_argument("--reports-dir", default=str(DEFAULT_REPORTS_DIR))
    parser.add_argument("--output", default=str(DEFAULT_OUTPUT_DIR))
    parser.add_argument("--cohorts", nargs="*",
                        choices=[name for name, _ in COHORTS])
    parser.add_argument("--models", nargs="*")
    parser.add_argument("--samples", type=int, default=2,
                        help="Number of samples per model/cohort (default 2)")
    parser.add_argument("--all-failures", action="store_true",
                        help="Draw every failing image, not just two samples")
    args = parser.parse_args(argv)
    if args.samples < 1:
        parser.error("--samples must be at least 1")

    manifest = build_manifest(
        cohorts=args.cohorts,
        models=args.models,
        reports_dir=args.reports_dir,
        output_dir=args.output,
        sample_limit=args.samples,
        all_failures=args.all_failures,
    )
    _print_manifest(manifest)
    return manifest


if __name__ == "__main__":
    main()