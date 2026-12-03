"""Panel-relative item localization, independent of screenshot resolution.

This is an experiment module, not production counter code. It locates the
"Reset the Holomem Board?" dialog, finds the bright quantity pills under each
cube/orb, and derives a crop box for the item grid. Nothing here assumes
1920x1080 or a fixed purple hue, so it can be reviewed on the phone captures
(2048x921) before any production change is made.

Pipeline, in order:

1. ``detect_panel`` samples the dialog fill at the image center and grows the
   largest connected region. Comparing against the image's own fill makes it
   tolerant of a warm/yellow cast, so no colour correction is needed here.
2. ``estimate_neutral_gains`` white-balances the image from its brightest
   pixels before pill detection, because a warm cast pushes the pills' HSV
   saturation past any fixed threshold. (Panel detection already ran.)
3. ``detect_pill_candidates`` + ``select_item_pills`` keep the dominant
   uniform-size capsule cluster: the per-item quantity pills. Text fragments
   and the larger currency/"-cost" pills are size outliers and drop out.
4. ``group_pill_rows`` clusters pills into rows and ``grid_geometry`` turns the
   pill grid into a crop box that the six-slot counter can consume.

Run it to review overlays::

    python -m experiments.experiment_scripts.panel_detection \
        --images experiments/experiment_files/different_resolution/2048x921
"""

import argparse
from pathlib import Path

import cv2
import numpy as np

import cube_counter as cc
from experiments.experiment_scripts.color_normalization import (
    FILTER_OFF_REFERENCE_BGR,
    apply_color_gains,
)


# --- Panel detection -------------------------------------------------------
PANEL_COLOR_TOLERANCE = 38.0     # L2 distance from the sampled dialog fill
PANEL_CENTER_SAMPLE_RADIUS = 10
PANEL_CLOSE_KERNEL = 9
PANEL_MIN_AREA_FRACTION = 0.05   # the dialog must cover at least this much

# --- White balance before pill detection -----------------------------------
NEUTRAL_PERCENTILE = 99.0        # brightest pixels used as the neutral patch

# --- Pill candidates -------------------------------------------------------
PILL_VALUE_MIN = 205             # HSV V floor after white balance
PILL_SAT_MAX = 45                # HSV S ceiling after white balance
PILL_MIN_AREA = 150
PILL_ASPECT_MIN = 1.3
PILL_ASPECT_MAX = 6.0
PILL_OPEN_KERNEL = 5
PILL_SIZE_TOLERANCE = 0.25       # relative width/height match for one cluster

# --- Rows and grid ---------------------------------------------------------
ROW_Y_TOLERANCE = 40             # pills within this many px share a row
TILE_HEIGHT_PER_SLOT = 0.9       # tile height as a fraction of the column pitch
PILL_PITCH_PER_WIDTH = 1.49      # fallback pitch when a row has one pill


def _validate_bgr(img_bgr, name="image"):
    if img_bgr is None or img_bgr.ndim != 3 or img_bgr.shape[2] != 3:
        raise ValueError(f"{name} must be a three-channel BGR array")


def _sample_center_bgr(img_bgr, radius=PANEL_CENTER_SAMPLE_RADIUS):
    height, width = img_bgr.shape[:2]
    cy, cx = height // 2, width // 2
    patch = img_bgr[
        max(cy - radius, 0):cy + radius,
        max(cx - radius, 0):cx + radius,
    ]
    if patch.size == 0:
        raise ValueError("Image is too small to sample its center")
    return np.median(patch.reshape(-1, 3), axis=0).astype(np.float32)


def detect_panel(img_bgr, tolerance=PANEL_COLOR_TOLERANCE,
                 min_area_fraction=PANEL_MIN_AREA_FRACTION):
    """Return ((left, top, right, bottom), report) for the dialog panel."""
    _validate_bgr(img_bgr)
    reference = _sample_center_bgr(img_bgr)
    distance = np.linalg.norm(img_bgr.astype(np.float32) - reference, axis=2)
    mask = (distance < tolerance).astype(np.uint8) * 255
    kernel = np.ones((PANEL_CLOSE_KERNEL, PANEL_CLOSE_KERNEL), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    count, _labels, stats, _centroids = cv2.connectedComponentsWithStats(mask, 8)
    if count <= 1:
        raise ValueError("Could not find a dialog panel")
    index = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    x, y, width, height, area = (int(value) for value in stats[index])
    area_fraction = area / float(img_bgr.shape[0] * img_bgr.shape[1])
    if area_fraction < min_area_fraction:
        raise ValueError(
            f"Largest panel covers only {area_fraction:.1%} of the image"
        )
    box = (x, y, x + width, y + height)
    report = {
        "panel_box": box,
        "reference_bgr": [float(value) for value in reference],
        "area_fraction": round(area_fraction, 4),
    }
    return box, report


def estimate_neutral_gains(img_bgr, percentile=NEUTRAL_PERCENTILE):
    """Return (gains, report) that white-balance the brightest pixels."""
    _validate_bgr(img_bgr)
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    threshold = float(np.percentile(gray, percentile))
    bright = img_bgr[gray >= threshold].astype(np.float32)
    if bright.size == 0:
        raise ValueError("Image is too dark to estimate a neutral reference")
    reference = np.median(bright, axis=0)
    if np.any(reference <= 0):
        raise ValueError("Neutral reference has a zero color channel")
    gains = FILTER_OFF_REFERENCE_BGR.astype(np.float32) / reference
    report = {
        "percentile": percentile,
        "reference_bgr": [float(value) for value in reference],
        "gains": [float(value) for value in gains],
    }
    return gains, report


def _iter_pill_candidates(img_bgr, region,
                          value_min=PILL_VALUE_MIN, sat_max=PILL_SAT_MAX,
                          min_area=PILL_MIN_AREA,
                          aspect_range=(PILL_ASPECT_MIN, PILL_ASPECT_MAX)):
    """Yield bright capsule candidates inside ``region`` in image coordinates."""
    left, top, right, bottom = region
    roi = img_bgr[top:bottom, left:right]
    if roi.size == 0:
        raise ValueError("Pill region is empty")

    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    mask = ((hsv[..., 2] > value_min) & (hsv[..., 1] < sat_max)).astype(np.uint8) * 255
    kernel = np.ones((PILL_OPEN_KERNEL, PILL_OPEN_KERNEL), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)

    count, _labels, stats, _centroids = cv2.connectedComponentsWithStats(mask, 8)
    aspect_min, aspect_max = aspect_range
    for x, y, width, height, area in stats[1:]:
        if area < min_area:
            continue
        aspect = width / float(max(height, 1))
        if not aspect_min <= aspect <= aspect_max:
            continue
        yield (left + int(x), top + int(y), int(width), int(height))


def _similar_size(size, reference, tolerance=PILL_SIZE_TOLERANCE):
    width, height = size
    ref_width, ref_height = reference
    return (
        abs(width - ref_width) <= tolerance * max(width, ref_width)
        and abs(height - ref_height) <= tolerance * max(height, ref_height)
    )


def select_item_pills(pills, tolerance=PILL_SIZE_TOLERANCE):
    """Keep the dominant uniform-size cluster: the per-item quantity pills."""
    groups = []
    for box in pills:
        size = (box[2], box[3])
        for group in groups:
            reference = (
                int(np.median([item[2] for item in group])),
                int(np.median([item[3] for item in group])),
            )
            if _similar_size(size, reference, tolerance):
                group.append(box)
                break
        else:
            groups.append([box])

    if not groups:
        return []

    def score(group):
        return (len(group), sum(item[2] * item[3] for item in group))

    return sorted(max(groups, key=score), key=lambda box: (box[1], box[0]))


def group_pill_rows(pills, y_tolerance=ROW_Y_TOLERANCE):
    """Cluster pills into rows by their top edge, left-to-right."""
    rows = []
    for box in sorted(pills, key=lambda item: (item[1], item[0])):
        if rows and abs(box[1] - rows[-1][0][1]) <= y_tolerance:
            rows[-1].append(box)
        else:
            rows.append([box])
    for row in rows:
        row.sort(key=lambda item: item[0])
    return rows


def estimate_pill_pitch(rows, pill_width):
    """Horizontal centre-to-centre spacing of the pills in the fullest row."""
    fullest = max(rows, key=len)
    if len(fullest) >= 2:
        lefts = sorted(box[0] for box in fullest)
        return float(np.median(np.diff(lefts)))
    return pill_width * PILL_PITCH_PER_WIDTH
def grid_geometry(rows, image_shape, panel_box, num_slots=cc.NUM_SLOTS,
                  tile_ratio=TILE_HEIGHT_PER_SLOT):
    """Return (crop_box, geometry) framing the item grid behind the pills."""
    if not rows:
        raise ValueError("No item rows to build a grid from")
    height, width = image_shape[:2]
    fullest = sorted(max(rows, key=len), key=lambda box: box[0])
    pill_width = int(np.median([box[2] for box in fullest]))
    pill_height = int(np.median([box[3] for box in fullest]))
    pitch = estimate_pill_pitch(rows, pill_width)

    all_pills = [box for row in rows for box in row]
    padding = max((pitch - pill_width) / 2.0, 0.0)
    left = int(round(min(box[0] for box in all_pills) - padding))
    right = int(round(left + num_slots * pitch))
    tile_height = int(round(tile_ratio * pitch))
    top = min(int(box[1]) - tile_height for box in all_pills)
    bottom = max(int(box[1] + box[3]) for box in all_pills)

    left = max(left, 0)
    top = max(top, 0, panel_box[1])
    right = min(right, width, panel_box[2])
    bottom = min(bottom, height, panel_box[3])
    if right <= left or bottom <= top:
        raise ValueError("Derived grid crop is empty")

    geometry = {
        "pitch": round(pitch, 2),
        "pill_width": pill_width,
        "pill_height": pill_height,
        "tile_height": tile_height,
        "columns": num_slots,
    }
    return (left, top, right, bottom), geometry


def locate_items(img_bgr, num_slots=cc.NUM_SLOTS):
    """Locate the panel, item pills, rows, and a crop box in one pass."""
    _validate_bgr(img_bgr)
    panel_box, panel_report = detect_panel(img_bgr)
    gains, normalization = estimate_neutral_gains(img_bgr)
    normalized = apply_color_gains(img_bgr, gains)

    candidates = list(_iter_pill_candidates(normalized, panel_box))
    item_pills = select_item_pills(candidates)
    if not item_pills:
        raise ValueError("No item quantity pills found inside the panel")
    rows = group_pill_rows(item_pills)
    crop_box, geometry = grid_geometry(
        rows, img_bgr.shape, panel_box, num_slots=num_slots
    )
    return {
        "panel": panel_box,
        "panel_report": panel_report,
        "normalization": normalization,
        "candidate_pills": candidates,
        "item_pills": item_pills,
        "rows": rows,
        "crop_box": crop_box,
        "geometry": geometry,
    }


def write_overlay(img_bgr, analysis, path):
    """Draw the panel, pill candidates, kept pills, rows, and crop box."""
    overlay = img_bgr.copy()
    left, top, right, bottom = analysis["panel"]
    cv2.rectangle(overlay, (left, top), (right, bottom), (0, 200, 0), 3)
    for x, y, width, height in analysis["candidate_pills"]:
        cv2.rectangle(overlay, (x, y), (x + width, y + height), (0, 0, 255), 1)
    for x, y, width, height in analysis["item_pills"]:
        cv2.rectangle(overlay, (x, y), (x + width, y + height), (0, 255, 255), 2)
    for row in analysis["rows"]:
        y = min(box[1] for box in row)
        x0 = min(box[0] for box in row)
        x1 = max(box[0] + box[2] for box in row)
        cv2.line(overlay, (x0, y - 6), (x1, y - 6), (255, 0, 255), 2)
    left, top, right, bottom = analysis["crop_box"]
    cv2.rectangle(overlay, (left, top), (right, bottom), (255, 255, 0), 3)
    label = f"items={len(analysis['item_pills'])} rows={len(analysis['rows'])}"
    cv2.putText(overlay, label, (left, max(top - 8, 16)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(path), overlay):
        raise OSError(f"Could not write overlay to {path}")
    return path


def save_crop(img_bgr, crop_box, path):
    """Write the item-grid crop, ready for ``label_gems.py --no-crop``."""
    left, top, right, bottom = crop_box
    crop = img_bgr[top:bottom, left:right]
    if crop.size == 0:
        raise ValueError("Grid crop is empty")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(path), crop):
        raise OSError(f"Could not write crop to {path}")
    return path


def build_parser():
    parser = argparse.ArgumentParser(
        description="Locate the dialog panel and per-item quantity pills "
                    "(experiment only; writes review overlays)."
    )
    parser.add_argument("--images", type=Path, required=True,
                        help="Folder of screenshots")
    parser.add_argument("--out", type=Path,
                        default=Path("experiments/experiment_files/experiments/panel_overlays"),
                        help="Folder for overlay PNGs")
    parser.add_argument("--no-overlays", action="store_true",
                        help="Only print the detected geometry")
    parser.add_argument("--save-crops", action="store_true",
                        help="Also write each item-grid crop under OUT/crops/")
    return parser


def main(argv=None):
    parser = build_parser()
    options = parser.parse_args(argv)
    image_paths = cc.find_images(str(options.images))
    if not image_paths:
        parser.error(f"No images found in {options.images}")

    for path in image_paths:
        name = Path(path).name
        img = cv2.imread(str(path))
        if img is None:
            print(f"{name}: could not read")
            continue
        try:
            analysis = locate_items(img)
        except ValueError as exc:
            print(f"{name}: {exc}")
            continue
        rows = [len(row) for row in analysis["rows"]]
        print(
            f"{name}: {img.shape[1]}x{img.shape[0]}  "
            f"panel={analysis['panel']}  "
            f"items={len(analysis['item_pills'])} rows={rows}  "
            f"crop={analysis['crop_box']}"
        )
        if not options.no_overlays:
            out = options.out / f"{Path(path).stem}_panel.png"
            write_overlay(img, analysis, out)
            print(f"  overlay -> {out}")
        if options.save_crops:
            crop_path = options.out / "crops" / Path(path).name
            save_crop(img, analysis["crop_box"], crop_path)
            print(f"  crop -> {crop_path}")


if __name__ == "__main__":
    main()