"""Measure per-class HSV gem bounds from labelled slots.

The production bounds in ``cube_counter.get_tuned_gem_bounds`` were hand-tuned
and the reasons for the individual numbers are not documented (see
``docs/cube_counter_experiments.md``). This module replaces guesswork with
measurement: it takes the labelled slot crops, isolates the coloured gem pixels
inside each gem tile, and reports the actual HSV distribution per class.

The output answers two questions:

1. Do the shipped bounds actually contain the gem pixels they claim to?
2. What bounds would the data itself support?

Pixels are attributed to a colour class by ground-truth label, never by the
shipped thresholds, so the measurement is independent of what it is checking.

Run it to review the suggested bounds::

    python -m experiments.experiment_scripts.hsv_sampling \
        --images experiments/experiment_files/cropped_output \
        --slot-ground-truth \
            experiments/experiment_files/color_experiment_labels/unfiltered_slot_ground_truth.json
"""

import argparse
import json
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np

import cube_counter as cc


# A pixel counts as "coloured" if it is this saturated and this bright. These
# floors are deliberately loose: they select candidate gem pixels, and the
# measurement below decides the real per-class range. They are not the bounds
# being tested.
CANDIDATE_MIN_SATURATION = 50
CANDIDATE_MIN_VALUE = 40

# Reject tiles whose largest blob is too small to be a gem. Guards against
# counting background texture when a slot's gem is faint or absent.
MIN_GEM_BLOB_AREA = 400

# The pale rounded tile the gem sits on. Used to exclude the game background
# that shows behind the tile's corners and would otherwise merge with the gem.
TILE_MAX_SATURATION = 60
TILE_MIN_VALUE = 175
MIN_TILE_AREA = 2000

# Region growing from the tile centre: half-width of the central window used to
# find the seed hue, and how far a pixel's hue may stray from that seed.
TILE_SEED_WINDOW = 12
GEM_HUE_TOLERANCE = 18

# The gem tile occupies the top part of the slot (below is the quantity pill).
GEM_TILE_TOP_FRAC = 0.0
GEM_TILE_BOTTOM_FRAC = cc.GEM_ZONE_BOTTOM_FRAC

# Percentiles reported per channel, and the pair used to suggest new bounds.
REPORT_PERCENTILES = (0.5, 2, 50, 98, 99.5)
SUGGEST_LOW_PERCENTILE = 0.5
SUGGEST_HIGH_PERCENTILE = 99.5


def _slot_crop(img_bgr, slot_index, num_slots=cc.NUM_SLOTS):
    """Returns the full-height column belonging to one slot."""
    width = img_bgr.shape[1] // num_slots
    return img_bgr[:, slot_index * width:(slot_index + 1) * width]


def gem_tile_hsv(img_bgr, slot_index, num_slots=cc.NUM_SLOTS):
    """Returns the HSV gem-tile region of one slot, excluding the pill band."""
    slot = _slot_crop(img_bgr, slot_index, num_slots)
    height = slot.shape[0]
    y0 = int(height * GEM_TILE_TOP_FRAC)
    y1 = int(height * GEM_TILE_BOTTOM_FRAC)
    return cv2.cvtColor(slot[y0:y1], cv2.COLOR_BGR2HSV)


def tile_mask(hsv_tile):
    """Returns a mask of the pale rounded tile that holds the gem.

    The gem sits on a near-white rounded square, and the game background behind
    that square's corners is often as saturated as the gem itself. Sampling
    "all saturated pixels" would therefore measure the background too, so the
    tile is found first and the gem is measured only inside it. The tile is the
    largest low-saturation, high-value blob; filling its contour also covers the
    gem, which reads as a hole in the pale area.
    """
    pale = (hsv_tile[..., 1] <= TILE_MAX_SATURATION).astype(np.uint8)
    pale &= (hsv_tile[..., 2] >= TILE_MIN_VALUE).astype(np.uint8)
    if not pale.any():
        return None

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    closed = cv2.morphologyEx(pale * 255, cv2.MORPH_CLOSE, kernel)
    contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None

    blob = max(contours, key=cv2.contourArea)
    if cv2.contourArea(blob) < MIN_TILE_AREA:
        return None

    filled = np.zeros(pale.shape, dtype=np.uint8)
    cv2.drawContours(filled, [blob], -1, 255, thickness=cv2.FILLED)
    # The gem can touch the tile edge, splitting the pale ring into a crescent
    # that no longer encloses the gem. The tile is convex (a rounded square), so
    # its convex hull restores the full tile and covers the gem's hole.
    hull = cv2.convexHull(blob)
    filled = np.zeros(pale.shape, dtype=np.uint8)
    cv2.drawContours(filled, [hull], -1, 255, thickness=cv2.FILLED)
    # Pull the boundary in so the rounded tile's own shaded edge is not sampled.
    return cv2.erode(filled, kernel, iterations=2)


def gem_centre(hsv_tile):
    """Returns the (x, y) seed point of the gem.

    The gem sits on the tile, and the crop is slot-centred, so the tile's centre
    is a reliable seed. It is inside the gem for both gem sizes.
    """
    return hsv_tile.shape[1] // 2, hsv_tile.shape[0] // 2


def _hue_delta(hue, reference, wrap=180):
    """Shortest distance between hue values on OpenCV's 0-179 hue circle."""
    delta = np.abs(hue.astype(np.int32) - int(reference)) % wrap
    return np.minimum(delta, wrap - delta)


def gem_blob_mask(hsv_tile):
    """Returns a mask of the gem itself, grown from the tile centre.

    Colour alone cannot separate the gem from the game background: a green gem
    and the green level behind the tile share a hue range, and they touch where
    the gem reaches the tile edge, so connected-component analysis merges them
    into one blob. The gem is instead isolated by region growing from the tile
    centre under a hue-similarity constraint, which keeps the connected gem and
    drops the background because the two only meet at a thin boundary.

    Taking the pixel at the exact centre is not enough on its own: glossy gems
    have a near-white specular highlight that fails any saturation floor. The
    seed hue is therefore taken from the most common hue in a small central
    window of saturated pixels.
    """
    tile = tile_mask(hsv_tile)
    if tile is None:
        return None

    cx, cy = gem_centre(hsv_tile)
    window = TILE_SEED_WINDOW
    y0, y1 = max(0, cy - window), min(hsv_tile.shape[0], cy + window)
    x0, x1 = max(0, cx - window), min(hsv_tile.shape[1], cx + window)

    centre_region = hsv_tile[y0:y1, x0:x1]
    centre_tile = tile[y0:y1, x0:x1] > 0
    saturated = (centre_region[..., 1] >= CANDIDATE_MIN_SATURATION) & centre_tile
    if not saturated.any():
        return None

    hues, counts = np.unique(centre_region[..., 0][saturated], return_counts=True)
    seed_hue = int(hues[np.argmax(counts)])

    similar = _hue_delta(hsv_tile[..., 0], seed_hue) <= GEM_HUE_TOLERANCE
    saturated = hsv_tile[..., 1] >= CANDIDATE_MIN_SATURATION
    bright = hsv_tile[..., 2] >= CANDIDATE_MIN_VALUE
    candidate = (similar & saturated & bright & (tile > 0)).astype(np.uint8)

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    closed = cv2.morphologyEx(candidate * 255, cv2.MORPH_CLOSE, kernel)

    count, labels, stats, _ = cv2.connectedComponentsWithStats(closed, 8)
    if count <= 1:
        return None

    # Keep the component that contains the centre; fall back to the largest.
    chosen = int(labels[cy, cx])
    if chosen == 0:
        areas = [(stats[i, cv2.CC_STAT_AREA], i) for i in range(1, count)]
        if not areas:
            return None
        chosen = max(areas)[1]

    if stats[chosen, cv2.CC_STAT_AREA] < MIN_GEM_BLOB_AREA:
        return None

    mask = np.zeros(closed.shape, dtype=np.uint8)
    mask[labels == chosen] = 255
    # Erode so anti-aliased gem/background edge pixels do not vote on the colour.
    return cv2.erode(mask, kernel, iterations=1)


def candidate_gem_pixels(hsv_tile):
    """Returns the HSV pixels of the gem inside ``hsv_tile``."""
    mask = gem_blob_mask(hsv_tile)
    if mask is None:
        return np.empty((0, 3), dtype=np.uint8)
    return hsv_tile[mask > 0]


def _hue_distance(hue, center, wrap=180):
    """Shortest distance between two OpenCV hues, respecting the 0/179 wrap."""
    delta = abs(int(hue) - int(center)) % wrap
    return min(delta, wrap - delta)


def collect_class_pixels(images_dir, slot_ground_truth):
    """Returns {label: Nx3 HSV array} of candidate gem pixels per class."""
    per_class = defaultdict(list)
    missing = []
    truth = slot_ground_truth["per_image"]

    for name, entry in sorted(truth.items()):
        path = Path(images_dir) / name
        if not path.exists():
            missing.append(name)
            continue
        img = cv2.imread(str(path))
        if img is None:
            missing.append(name)
            continue

        for slot_index, slot in entry.get("slots", {}).items():
            label = slot.get("label")
            if not label:
                continue
            pixels = candidate_gem_pixels(gem_tile_hsv(img, int(slot_index)))
            if len(pixels):
                per_class[label].append(pixels)

    return per_class, missing


def summarise_class(arrays):
    """Returns per-channel percentiles and a unimodal hue summary."""
    stacked = np.vstack(arrays)
    hue = stacked[:, 0].astype(np.int32)

    summary = {
        "pixels": int(len(stacked)),
        "slots": int(len(arrays)),
        "percentiles": {},
    }
    for index, channel in enumerate(("h", "s", "v")):
        values = stacked[:, index]
        summary["percentiles"][channel] = {
            str(p): round(float(np.percentile(values, p)), 1)
            for p in REPORT_PERCENTILES
        }

    # Red sits on both sides of the hue wrap, so a plain median is meaningless
    # there. Report the circular mean and the spread around it instead.
    angles = hue.astype(np.float64) * (2 * np.pi / 180.0)
    mean_angle = np.arctan2(np.sin(angles).mean(), np.cos(angles).mean())
    circular_center = float(mean_angle * 180.0 / (2 * np.pi)) % 180.0
    # A mean that lands a hair below zero wraps to just under 180; snap it so the
    # centre reads as 0 rather than as the far end of the circle.
    circular_center = round(circular_center, 1)
    if circular_center >= 179.9:
        circular_center = 0.0
    summary["hue_center"] = circular_center
    distances = np.array([_hue_distance(h, circular_center) for h in hue])
    summary["hue_spread"] = {
        "p0_5": round(float(np.percentile(distances, 0.5)), 1),
        "p99_5": round(float(np.percentile(distances, 99.5)), 1),
    }
    return summary


def suggest_bounds(summary):
    """Returns the HSV range(s) covering the measured gem.

    The range is built around the circular hue centre and is allowed to extend
    past the ends of OpenCV's 0-179 hue circle. A range that crosses the wrap is
    split into two bands, because a single ``(lower, upper)`` pair cannot express
    a hue window that contains 0.
    """
    sat_low = int(round(summary["percentiles"]["s"][str(SUGGEST_LOW_PERCENTILE)]))
    val_low = int(round(summary["percentiles"]["v"][str(SUGGEST_LOW_PERCENTILE)]))
    center = summary["hue_center"]
    low_raw = center - summary["hue_spread"]["p0_5"]
    high_raw = center + summary["hue_spread"]["p99_5"]

    def clamp(value):
        return int(round(min(179, max(0, value))))

    bands = []
    wraps_low = low_raw < 0
    wraps_high = high_raw > 179

    if wraps_low:
        bands.append(([clamp(180 + low_raw), sat_low, val_low], [179, 255, 255]))
        bands.append(([0, sat_low, val_low], [clamp(high_raw), 255, 255]))
    elif wraps_high:
        bands.append(([clamp(low_raw), sat_low, val_low], [179, 255, 255]))
        bands.append(([0, sat_low, val_low], [clamp(high_raw - 180), 255, 255]))
    else:
        bands.append(([clamp(low_raw), sat_low, val_low], [clamp(high_raw), 255, 255]))

    return {"wraps": wraps_low or wraps_high, "bands": bands}


def coverage(pixels, bands):
    """Fraction of measured pixels the given bands would select."""
    total = len(pixels)
    if not total:
        return 1.0
    hit = np.zeros(total, dtype=bool)
    for lower, upper in bands:
        lower = np.array(lower)
        upper = np.array(upper)
        inside = np.all((pixels >= lower) & (pixels <= upper), axis=1)
        hit |= inside
    return float(hit.mean())


def compare_to_shipped(per_class, summaries):
    """Reports how much of each class's gem pixels the shipped bounds capture."""
    shipped = cc.get_tuned_gem_bounds()
    rows = []
    for label, arrays in sorted(per_class.items()):
        colour = label.split()[0]
        if colour not in shipped:
            continue
        stacked = np.vstack(arrays)
        rows.append({
            "label": label,
            "pixels": int(len(stacked)),
            "slots": summaries[label]["slots"],
            "shipped_bands": shipped[colour],
            "shipped_coverage_pct": round(100 * coverage(stacked, shipped[colour]), 2),
        })
    return rows


def _format_bands(bands):
    return ", ".join(f"[{lo}, {hi}]" for lo, hi in bands)


def build_report(images_dir, slot_ground_truth_path):
    slot_ground_truth = json.loads(Path(slot_ground_truth_path).read_text())
    per_class, missing = collect_class_pixels(images_dir, slot_ground_truth)

    summaries = {label: summarise_class(arrays) for label, arrays in per_class.items()}
    suggestions = {label: suggest_bounds(summary) for label, summary in summaries.items()}
    shipped = compare_to_shipped(per_class, summaries)

    return {
        "images_dir": str(images_dir),
        "slot_ground_truth": str(slot_ground_truth_path),
        "candidate_thresholds": {
            "min_saturation": CANDIDATE_MIN_SATURATION,
            "min_value": CANDIDATE_MIN_VALUE,
            "gem_tile_top_frac": GEM_TILE_TOP_FRAC,
            "gem_tile_bottom_frac": GEM_TILE_BOTTOM_FRAC,
        },
        "missing_images": missing,
        "classes": summaries,
        "suggested_bounds": suggestions,
        "shipped_bounds_coverage": shipped,
    }


def _print_report(report):
    print(f"images: {report['images_dir']}")
    print(f"ground truth: {report['slot_ground_truth']}")
    if report["missing_images"]:
        print(f"WARNING: {len(report['missing_images'])} image(s) not found")
    print()

    print("## Measured per-class HSV (gem-tile pixels only)")
    print()
    print("| Label | Slots | Pixels | Hue centre | H 0.5% | H 99.5% | S 0.5% | S 99.5% | V 0.5% | V 99.5% |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for label, summary in sorted(report["classes"].items()):
        p = summary["percentiles"]
        print(
            f"| {label} | {summary['slots']} | {summary['pixels']} | "
            f"{summary['hue_center']} | {p['h'][str(SUGGEST_LOW_PERCENTILE)]} | "
            f"{p['h'][str(SUGGEST_HIGH_PERCENTILE)]} | {p['s'][str(SUGGEST_LOW_PERCENTILE)]} | "
            f"{p['s'][str(SUGGEST_HIGH_PERCENTILE)]} | {p['v'][str(SUGGEST_LOW_PERCENTILE)]} | "
            f"{p['v'][str(SUGGEST_HIGH_PERCENTILE)]} |"
        )
    print()

    print("## Does the shipped hand-tuned bound contain its class?")
    print()
    print("| Label | Slots | Shipped bands | Gem pixels captured |")
    print("|---|---|---|---|")
    for row in report["shipped_bounds_coverage"]:
        print(
            f"| {row['label']} | {row['slots']} | {_format_bands(row['shipped_bands'])} | "
            f"{row['shipped_coverage_pct']}% |"
        )
    print()

    print("## Bounds the data supports")
    print()
    for label, suggestion in sorted(report["suggested_bounds"].items()):
        note = " (crosses the hue wrap)" if suggestion["wraps"] else ""
        print(f"- {label}: {_format_bands(suggestion['bands'])}{note}")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Measure per-class HSV gem bounds from labelled slots."
    )
    parser.add_argument(
        "--images",
        default="experiments/experiment_files/cropped_output",
        help="Directory of cropped 6-slot strips",
    )
    parser.add_argument(
        "--slot-ground-truth",
        default=(
            "experiments/experiment_files/color_experiment_labels/"
            "unfiltered_slot_ground_truth.json"
        ),
        help="Slot-level ground truth JSON",
    )
    parser.add_argument("--output", help="Optional path to write the JSON report")
    args = parser.parse_args(argv)

    report = build_report(args.images, args.slot_ground_truth)
    if args.output:
        Path(args.output).write_text(json.dumps(report, indent=1) + "\n")
        print(f"wrote {args.output}\n")
    _print_report(report)
    return report


if __name__ == "__main__":
    main()