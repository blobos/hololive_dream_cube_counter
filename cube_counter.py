#!/usr/bin/env python3
"""
Gem / cube counter
==================
Reads gem inventory screenshots, detects which of the 6 slots hold a gem (and
its colour), OCRs the quantity printed under each gem, and sums everything up.

Pipeline (each stage is its own function so you can edit/replace it freely):

    expand_archives()      loose images + zips / 7z (even nested) -> folders of screenshots
    crop_images()          full screenshots -> cropped strips
    count_gems()           one image -> {"red small": 40, ...}
        apply_color_thresholds()   HSV colour masks             <-- colour tuning lives here
        detect_gems_by_grid()      which slot has which colour
        ocr_all_slots()            read the number under each gem
 dict
    cumulative_gem_count() every image in a folder -> grand total
    add_extra_gems()       optionally type in extra gems by hand

Install:
    pip install rapidocr onnxruntime opencv-python numpy Pillow
    pip install py7zr                  # only needed for .7z input (.zip needs nothing extra)
                                       # pyunpack + patool work too, but they need a 7-Zip
                                       # binary (7z/7zz) on PATH; py7zr is pure Python

    OCR is RapidOCR (PP-OCRv6, ONNX) in recognition-only mode. That needs no
    PyTorch, runs CPU-only, and needs no GPU.

Usage (any mix of image files, zips, 7z files and folders; single or several
images; zips inside zips are opened too):
    python cube_counter.py screenshot.png
    python cube_counter.py one.png two.png *.png
    python cube_counter.py Screenshots.zip
    python cube_counter.py a.zip b.zip some_folder/
    python cube_counter.py temp/cropped_output/ --no-crop # already-cropped images
    python cube_counter.py a.zip --row-aware             # wrapped two-row dialogs
    python cube_counter.py a.zip --auto-crop             # locate the dialog panel
    python cube_counter.py a.zip --color-normalization pill-neutral
    python cube_counter.py a.zip --debug                 # save masks / OCR crops
    python cube_counter.py a.zip --no-extras

    --row-aware needs the colour detector and --color-normalization none;
    --auto-crop works on full screenshots (not with --no-crop).
"""

import argparse
import os
import re
import shutil
import sys
import zipfile
from collections import Counter

import cv2
import numpy as np
from PIL import Image


# =============================================================================
# CONFIG  -- the stuff you're most likely to tweak
# =============================================================================

# Crop box applied to each full screenshot: (left, top, right, bottom)
CROP_BOX = (363, 335, 1557, 560)

# Where things go
EXTRACT_DIR = os.path.join("temp", "extracted_images")
CROPPED_DIR = os.path.join("temp", "cropped_output")
DEBUG_DIR = "debug_output"

IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".bmp")
ARCHIVE_EXTENSIONS = (".zip", ".7z")

# Loose image files passed as sources are copied into this subfolder of
# EXTRACT_DIR, so the rest of the pipeline keeps working on folders only.
LOOSE_IMAGES_SUBDIR = "_loose_images"

# Layout of the cropped strip
NUM_SLOTS = 6                 # slots are equal-width columns
MIN_SLOT_PCT = 5.0            # % of a slot's gem area that must match a colour to count as a gem
MIN_COLOR_DOMINANCE = 2.1     # strongest colour mask must be this many times the runner-up

# Colour-mode layout
GEM_ZONE_BOTTOM_FRAC = 0.70   # colour masks only look at the top 70% (the gem tile), so the
                              # blue quantity digits below can't be mistaken for a blue gem
PILL_ZONE_FRAC = (0.73, 0.89) # vertical span of the quantity pill (used to tell if a slot is occupied)
PILL_MIN_FRAC = 0.5           # fraction of light, unsaturated pixels needed to call a slot occupied
SIZE_SOLIDITY_THRESHOLD = 0.92  # shape solidity at/above this = small diamond, below = big star

# OCR region: the bottom strip of each slot, with side margins trimmed
TEXT_ROI_TOP_FRAC = 0.72      # quantity pill sits at ~72-90% of the strip height; 0.80 cut the digits in half
TEXT_ROI_TRIM_X_FRAC = 0.15   # trim 15% off each side to drop the capsule border
OCR_UPSCALE = 3
OCR_ALLOWLIST = "0123456789.kK"
# OCR is RapidOCR (PP-OCRv6, ONNX) with the detector and orientation classifier
# OFF. Only the recogniser loads, so there is no PyTorch dependency, nothing to
# download beyond the small ONNX weights, and it runs CPU-only.
#
# Recognition-only works here because the crop is already isolated: the slot
# crop below trims the capsule border, which is what a detector would otherwise
# have to find. EasyOCR could not do this -- its recogniser read the rounded
# pill ends as digits -- but RapidOCR's reads the trimmed crop cleanly.


# How gems are identified:
#   "color"    = HSV colour masks (see get_tuned_gem_bounds); size (small/big) is
#                read from the gem's SHAPE (diamond vs 4-point star).
#   "template" = match each slot against saved gem icons (colour AND size in one
#                step). Needs templates, see make_templates().
DETECTOR = "color"
TEMPLATE_DIR = "gem_templates"
TEMPLATE_MIN_SCORE = 0.85     # 0-1 match score needed to accept a slot as that gem
# Patch of the gem tile used as the template: (x0, y0, x1, y1) in cropped-strip
# pixels, relative to the left edge of slot 0. Inner part of the tile (gem + a bit of background).
SLOT_TEMPLATE_BOX = (33, 10, 153, 150)

# Output ordering / emoji
LABEL_ORDER = [
    "red small", "red big",
    "blue small", "blue big",
    "yellow small", "yellow big",
    "green small", "green big",
]
EMOJI = {
    "red small": "🔴",    "red big": "🟥",
    "blue small": "🔵",   "blue big": "🟦",
    "green small": "🟢",  "green big": "🟩",
    "yellow small": "🟡", "yellow big": "🟨",
}


# =============================================================================
# COLOUR DETECTION  -- edit the bounds here
# =============================================================================

def get_tuned_gem_bounds():
    """
    OpenCV HSV bounds (H: 0-179, S: 0-255, V: 0-255).

    Each colour maps to a LIST of (lower, upper) ranges, so a colour can have
    more than one band. That matters for red, whose hue wraps around 0/179:
    a single range can only cover one side of the wrap.

    High minimum saturation isolates vibrant gems from pale UI backgrounds.
    """
    return {
        "blue":   [([95, 120, 80],  [125, 255, 255])],
        "green":  [([60, 120, 80],  [95, 255, 255])],
        "yellow": [([18, 120, 100], [38, 255, 255])],
        "red":    [([160, 60, 80],  [179, 255, 255])],
        # If red is being missed, it probably also needs the low-hue side of
        # the wrap. Uncomment this second band (and tune it):
        #   ([0, 60, 80], [10, 255, 255]),
    }


def apply_color_thresholds(img_bgr):
    """Returns {color_name: binary_mask} for the strip image."""
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    masks = {}

    for color_name, ranges in get_tuned_gem_bounds().items():
        mask = np.zeros(hsv.shape[:2], dtype=np.uint8)
        for lower, upper in ranges:
            mask |= cv2.inRange(hsv, np.array(lower), np.array(upper))
        masks[color_name] = mask

    return masks


# =============================================================================
# SLOT DETECTION  (colour mode)
# =============================================================================

def _slot_slice(mask, slot_index, num_slots=NUM_SLOTS):
    """Returns the vertical column of `mask` belonging to one slot."""
    slot_width = mask.shape[1] // num_slots
    return mask[:, slot_index * slot_width:(slot_index + 1) * slot_width]


def find_occupied_slots(img_bgr, num_slots=NUM_SLOTS):
    """
    Returns the slot indices that hold an item, judged by whether the light
    quantity pill is present under it. Includes the orb.
    """
    h, w, _ = img_bgr.shape
    slot_width = w // num_slots
    y0, y1 = int(h * PILL_ZONE_FRAC[0]), int(h * PILL_ZONE_FRAC[1])
    pad_x = int(slot_width * 0.18)
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)

    occupied = []
    for i in range(num_slots):
        zone = hsv[y0:y1, i * slot_width + pad_x:(i + 1) * slot_width - pad_x]
        light = (zone[..., 1] < 50) & (zone[..., 2] > 190)
        if light.mean() >= PILL_MIN_FRAC:
            occupied.append(i)
    return occupied


def classify_size(slot_mask):
    """
    Decides small vs big from the SHAPE of the gem in a colour mask.
    Small gems are diamonds (convex, solidity ~0.98); big gems are 4-point
    stars (concave, solidity ~0.7-0.85). Raw pixel counts don't separate them
    because the colour masks cover different amounts per colour.
    Returns (size, solidity).
    """
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    closed = cv2.morphologyEx(slot_mask, cv2.MORPH_CLOSE, kernel)  # bridge gaps from patchy highlights
    contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return "small", 0.0
    blob = max(contours, key=cv2.contourArea)
    solidity = cv2.contourArea(blob) / max(cv2.contourArea(cv2.convexHull(blob)), 1)
    return ("small" if solidity >= SIZE_SOLIDITY_THRESHOLD else "big"), round(float(solidity), 2)


def detect_gems_by_grid(masks, slot_indices, min_pct_threshold=MIN_SLOT_PCT, num_slots=NUM_SLOTS):
    """
    For each candidate slot, picks the colour whose mask covers the most of the
    slot, then reads small/big from the shape.
    Returns {slot_index: {"color", "size", "label", "slot_index", "signal_pct", "solidity"}}.
    Occupied slots without a confident, dominant gem colour (such as the orb)
    are ignored and reported.
    """
    slots = {}

    for i in slot_indices:
        best_color, best_pct = None, 0.0
        second_best_pct = 0.0
        for color_name, mask in masks.items():
            slot = _slot_slice(mask, i, num_slots)
            pct = cv2.countNonZero(slot) / slot.size * 100
            if pct > best_pct:
                second_best_pct = best_pct
                best_color, best_pct = color_name, pct
            elif pct > second_best_pct:
                second_best_pct = pct

        if (best_color is None or best_pct < min_pct_threshold
                or best_pct < second_best_pct * MIN_COLOR_DOMINANCE):
            print(f"  INFO: slot {i} has no confident gem colour "
                  f"(best {best_pct:.1f}%, runner-up {second_best_pct:.1f}%); "
                  "ignoring it")
            continue

        size, solidity = classify_size(_slot_slice(masks[best_color], i, num_slots))
        slots[i] = {
            "color": best_color,
            "size": size,
            "label": f"{best_color} {size}",
            "slot_index": i,
            "signal_pct": round(best_pct, 1),
            "solidity": solidity,
        }

    return slots


def inspect_slot_percentages(masks, num_slots=NUM_SLOTS):
    """Debug helper: prints the % of matching pixels per slot for each colour.
    Handy when tuning the HSV bounds."""
    for color_name, mask in masks.items():
        pcts = [
            round(cv2.countNonZero(_slot_slice(mask, i, num_slots)) / _slot_slice(mask, i, num_slots).size * 100, 1)
            for i in range(num_slots)
        ]
        print(f"[{color_name.upper()}] Slot %: {pcts}")


# =============================================================================
# TEMPLATE DETECTION  (alternative to colour masks)
# =============================================================================

_templates = None


def make_templates(screenshot_path, labels, templates_dir=TEMPLATE_DIR, crop_box=CROP_BOX):
    """
    One-time setup: saves gem icons from a screenshot as templates.

    labels = what is in each slot, left to right, using None for slots to skip
             (empty slots, the orb, anything that isn't a gem), e.g.
             ["blue small", "blue big", None, "yellow small", "yellow big"]
    Pass crop_box=None if the image is already cropped.
    You need every gem type (4 colours x small/big) saved at least once.
    """
    img = cv2.imread(screenshot_path)
    if img is None:
        raise FileNotFoundError(f"Could not read image: {screenshot_path}")
    if crop_box is not None:
        l, t, r, b = crop_box
        img = img[t:b, l:r]

    os.makedirs(templates_dir, exist_ok=True)
    slot_width = img.shape[1] // NUM_SLOTS
    x0, y0, x1, y1 = SLOT_TEMPLATE_BOX

    for i, label in enumerate(labels):
        if not label:
            continue
        patch = img[y0:y1, i * slot_width + x0:i * slot_width + x1]
        path = os.path.join(templates_dir, label.replace(" ", "_") + ".png")
        cv2.imwrite(path, patch)
        print(f"Saved template '{label}' -> {path}")


def load_templates(templates_dir=TEMPLATE_DIR):
    """Loads {label: image} from the templates folder (cached after the first call)."""
    global _templates
    if _templates is None:
        _templates = {}
        if os.path.isdir(templates_dir):
            for name in sorted(os.listdir(templates_dir)):
                if name.lower().endswith(".png"):
                    label = os.path.splitext(name)[0].replace("_", " ")
                    _templates[label] = cv2.imread(os.path.join(templates_dir, name))
    if not _templates:
        raise RuntimeError(
            f"No gem templates found in '{templates_dir}/'. Create them once with "
            "make_templates(screenshot, labels), or set DETECTOR = 'color'.")
    return _templates


def match_slot(slot_img, templates):
    """Returns (best_label, best_score) for one slot column."""
    best_label, best_score = None, -1.0
    for label, tpl in templates.items():
        score = float(cv2.matchTemplate(slot_img, tpl, cv2.TM_CCOEFF_NORMED).max())
        if score > best_score:
            best_label, best_score = label, score
    return best_label, best_score


def detect_gems_by_template(img_bgr, min_score=TEMPLATE_MIN_SCORE, num_slots=NUM_SLOTS, verbose=False):
    """
    Matches every slot against the saved gem templates. Slots whose best score
    is below min_score (empty slot, orb tile, ...) are ignored.
    Returns the same slot dicts as detect_gems_by_grid, but already labelled.
    """
    templates = load_templates()
    slot_width = img_bgr.shape[1] // num_slots
    slots = {}

    for i in range(num_slots):
        column = img_bgr[:, i * slot_width:(i + 1) * slot_width]
        label, score = match_slot(column, templates)
        if verbose:
            print(f"  [debug] slot {i}: best '{label}' score {score:.2f}"
                  f"{'' if score >= min_score else '  (below threshold, ignored)'}")
        if score >= min_score:
            color, size = label.split(" ")
            slots[i] = {"color": color, "size": size, "label": label,
                        "slot_index": i, "signal_pct": round(score * 100, 1)}
    return slots


# =============================================================================
# OCR  (quantity under each gem)
# =============================================================================

_reader = None


def get_reader():
    """Creates the RapidOCR recognition-only reader once, on first use."""
    global _reader
    if _reader is None:
        from rapidocr import RapidOCR  # lazy: the rest of the script runs without it
        _reader = RapidOCR(params={
            "Global.log_level": "error",
            "Global.use_det": False,   # no detector: the slot crop is already isolated
            "Global.use_cls": False,   # no angle classifier: the pills are never rotated
            "Global.use_rec": True,
        })
    return _reader


def _reader_text(output):
    """Joins RapidOCR's recognised lines into one string."""
    texts = getattr(output, "txts", None)
    if not texts:
        return ""
    return "".join(texts)


def parse_quantity(text):
    """Converts strings like '40', '325', '1K', '4.1K', '2.5M' into ints."""
    if not text:
        return 0

    cleaned = text.upper().strip().replace(" ", "")
    match = re.search(r"(\d+(?:\.\d+)?)\s*([KMB])?", cleaned)
    if not match:
        return 0

    val_str, suffix = match.groups()
    multipliers = {"K": 1_000, "M": 1_000_000, "B": 1_000_000_000}
    return int(round(float(val_str) * multipliers.get(suffix, 1)))


def preprocess_slot_text(img_bgr, slot_index, num_slots=NUM_SLOTS):
    """Crops the quantity text under one slot and prepares it for OCR."""
    h, w, _ = img_bgr.shape
    slot_width = w // num_slots

    roi = img_bgr[int(h * TEXT_ROI_TOP_FRAC):h,
                  slot_index * slot_width:(slot_index + 1) * slot_width]

    # Trim side margins to remove dark capsule borders
    pad_x = int(roi.shape[1] * TEXT_ROI_TRIM_X_FRAC)
    roi = roi[:, pad_x:roi.shape[1] - pad_x]

    roi = cv2.resize(roi, (0, 0), fx=OCR_UPSCALE, fy=OCR_UPSCALE, interpolation=cv2.INTER_CUBIC)

    # Grayscale + contrast stretch, then back to 3-channel as the recogniser expects
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    gray = cv2.normalize(gray, None, 0, 255, cv2.NORM_MINMAX)
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)


def ocr_slot_quantity(img_bgr, slot_index, num_slots=NUM_SLOTS,
                      ocr_recognizer=None, ocr_preprocessor=None):
    """Reads the quantity for one slot. Returns (count, raw_text, processed_img)."""
    preprocess = (
        preprocess_slot_text if ocr_preprocessor is None else ocr_preprocessor
    )
    processed = preprocess(img_bgr, slot_index, num_slots)

    if ocr_recognizer is not None:
        raw_text = ocr_recognizer(processed)
    else:
        reader = get_reader()
        # Recognition-only: det and cls are off, so the whole crop is read as one
        # line. The slot crop above is already trimmed to the digits.
        output = reader(processed, use_det=False, use_cls=False, use_rec=True)
        raw_text = _reader_text(output)

    return parse_quantity(raw_text), raw_text, processed


def ocr_all_slots(img_bgr, slots, debug_dir=None, tag="",
                  ocr_recognizer=None, ocr_preprocessor=None):
    """Adds a 'count' to every detected slot dict (in place) and returns it."""
    for slot_index, info in slots.items():
        if ocr_recognizer is None and ocr_preprocessor is None:
            count, raw_text, processed = ocr_slot_quantity(img_bgr, slot_index)
        else:
            count, raw_text, processed = ocr_slot_quantity(
                img_bgr,
                slot_index,
                ocr_recognizer=ocr_recognizer,
                ocr_preprocessor=ocr_preprocessor,
            )
        info["count"] = count

        if debug_dir:
            print(f"  [debug] {tag} slot {slot_index}: OCR '{raw_text}' -> {count}")
            save_debug_image(debug_dir, f"{tag}_slot{slot_index}_ocr.png", processed)

    return slots


# =============================================================================
# INVENTORY
# =============================================================================

def build_inventory(slots):
    """Turns labelled slots (after OCR) into {"red small": 4100, ...}.
    If two slots end up with the same label, their counts are added."""
    inventory = {}
    for info in slots.values():
        inventory[info["label"]] = inventory.get(info["label"], 0) + info["count"]
    return slots, inventory


# =============================================================================
# SINGLE-IMAGE PIPELINE
# =============================================================================

def save_debug_image(debug_dir, filename, img):
    os.makedirs(debug_dir, exist_ok=True)
    cv2.imwrite(os.path.join(debug_dir, filename), img)


def auto_crop_box(image_path, crop_box=CROP_BOX):
    """
    CROP_BOX for a full screenshot, None for an image that is already a strip.

    Lets every caller (CLI, labeller, tests) feed the pipeline the same way::

        crop = cc.auto_crop_box(path)
        slots, inventory = cc.count_gems(path, crop_box=crop)
    """
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")
    left, top, right, bottom = crop_box
    if img.shape[1] == right - left and img.shape[0] == bottom - top:
        return None
    return crop_box


def count_gems(image_path, crop_box=None, min_pct_threshold=MIN_SLOT_PCT, debug=False,
               ocr_recognizer=None, ocr_preprocessor=None,
               row_aware=False, auto_crop=False, color_normalization="none"):
    """
    Full pipeline for one screenshot.

    crop_box : optional (left, top, right, bottom) applied before processing
    debug    : if True, prints OCR results and saves masks + OCR crops to DEBUG_DIR
    ocr_recognizer : optional callable that reads one preprocessed quantity crop
    ocr_preprocessor : optional callable that prepares a quantity crop
    row_aware : count each quantity-pill row separately, so a dialog that wraps
                onto a second row is not read as one strip
    auto_crop : locate the dialog panel instead of using ``crop_box``
    color_normalization : ``"none"`` or ``"pill-neutral"``; the latter
                white-balances the strip from its quantity-pill band before
                colour detection

    Returns (slots, inventory), e.g. inventory = {"blue small": 40, "blue big": 1000, ...}
    """
    if color_normalization not in {"none", "pill-neutral"}:
        raise ValueError(f"Unknown color normalization: {color_normalization}")
    if color_normalization != "none" and DETECTOR != "color":
        raise ValueError("Color normalization requires the color detector")

    if row_aware:
        if DETECTOR != "color":
            raise ValueError("Row-aware counting requires the color detector")
        if color_normalization != "none":
            raise ValueError("Row-aware counting requires color_normalization='none'")

        # The experiment modules are the validated implementation; import them
        # lazily so ``cube_counter`` still imports without the experiments tree.
        from experiments.experiment_scripts import row_counting

        if auto_crop:
            crop_mode, row_crop_box = "panel", None
        elif crop_box is not None:
            crop_mode, row_crop_box = "fixed", crop_box
        else:
            crop_mode, row_crop_box = "none", None
        return row_counting.count_gems_row_aware(
            image_path,
            min_pct_threshold=min_pct_threshold,
            ocr_recognizer=ocr_recognizer,
            ocr_preprocessor=ocr_preprocessor,
            crop_mode=crop_mode,
            crop_box=row_crop_box,
        )

    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    if auto_crop:
        from experiments.experiment_scripts import panel_detection

        crop_box = panel_detection.locate_items(img)["crop_box"]

    if crop_box is not None:
        l, t, r, b = crop_box
        img = img[t:b, l:r]

    debug_dir = DEBUG_DIR if debug else None
    tag = os.path.splitext(os.path.basename(image_path))[0]

    # 1+2. Which slots contain a gem, and which one
    if debug:
        print(f"[debug] {tag}")
        if auto_crop:
            print(f"  [debug] auto crop box: {crop_box}")

    # Pill-neutral corrects only what the colour detector sees; OCR keeps
    # reading the original pixels, exactly as the experiment runner does.
    detection_img = img
    if color_normalization == "pill-neutral":
        from experiments.experiment_scripts.color_normalization import (
            normalize_from_pill_band,
        )

        detection_img, normalization_report = normalize_from_pill_band(img)
        if debug:
            gains = ", ".join(f"{gain:.3f}" for gain in normalization_report["gains"])
            print(f"  [debug] pill-neutral gains: {gains}")

    if DETECTOR == "template":
        slots = detect_gems_by_template(detection_img, verbose=debug)
    else:
        occupied = find_occupied_slots(detection_img)
        gem_zone = detection_img[:int(detection_img.shape[0] * GEM_ZONE_BOTTOM_FRAC)]
        masks = apply_color_thresholds(gem_zone)
        slots = detect_gems_by_grid(masks, occupied, min_pct_threshold=min_pct_threshold)
        if debug:
            for color_name, mask in masks.items():
                save_debug_image(debug_dir, f"{tag}_mask_{color_name}.png", mask)
            inspect_slot_percentages(masks)
            for i, info in slots.items():
                print(f"  [debug] slot {i}: {info['label']} "
                      f"(colour {info['signal_pct']}%, solidity {info['solidity']})")

    # 3. OCR the quantity under each detected gem
    if ocr_recognizer is None and ocr_preprocessor is None:
        slots = ocr_all_slots(img, slots, debug_dir=debug_dir, tag=tag)
    else:
        slots = ocr_all_slots(
            img,
            slots,
            debug_dir=debug_dir,
            tag=tag,
            ocr_recognizer=ocr_recognizer,
            ocr_preprocessor=ocr_preprocessor,
        )

    # 4. Build the inventory dict
    return build_inventory(slots)


# =============================================================================
# BATCH PIPELINE  (works on lists of image paths)
# =============================================================================

def find_images(folder):
    """Recursively lists every image under a folder."""
    found = []
    for root, _dirs, filenames in os.walk(folder):
        for filename in sorted(filenames):
            if filename.lower().endswith(IMAGE_EXTENSIONS):
                found.append(os.path.join(root, filename))
    return found


def count_gems_in_paths(paths, **kwargs):
    """Runs count_gems on each image path. Returns {path: inventory}."""
    per_image = {}
    for path in paths:
        try:
            _, inventory = count_gems(path, **kwargs)
            per_image[path] = inventory
        except Exception as e:
            print(f"Failed on {path}: {e}")
    return per_image


def cumulative_gem_count(paths, **kwargs):
    """Counts every image and sums the inventories. Returns (totals, per_image)."""
    per_image = count_gems_in_paths(paths, **kwargs)
    total = Counter()
    for inventory in per_image.values():
        total.update(inventory)
    return dict(total), per_image


# =============================================================================
# PREP: ARCHIVES + CROP
# =============================================================================

def is_archive(name):
    return name.lower().endswith(ARCHIVE_EXTENSIONS)


def is_image(name):
    return name.lower().endswith(IMAGE_EXTENSIONS)


def reset_dir(path):
    """Deletes and recreates a working folder so stale files from earlier runs
    never get counted."""
    shutil.rmtree(path, ignore_errors=True)
    os.makedirs(path, exist_ok=True)


def extract_archive(archive_path, dest_dir):
    """
    Extracts one archive into dest_dir.

    .zip uses the standard library. .7z goes through py7zr, which is pure
    Python and therefore needs no 7-Zip program installed. pyunpack/patool is
    only a fallback: it shells out to an external unpacker (7z, 7zz, unar, ...),
    so it fails with "patool can not unpack" when none of those is on PATH.
    """
    os.makedirs(dest_dir, exist_ok=True)
    lower = archive_path.lower()

    if lower.endswith(".zip"):
        with zipfile.ZipFile(archive_path) as zf:
            zf.extractall(dest_dir)
        return

    if lower.endswith(".7z"):
        try:
            import py7zr
        except ImportError:
            py7zr = None
        if py7zr is not None:
            try:
                with py7zr.SevenZipFile(archive_path) as zf:
                    zf.extractall(dest_dir)
                return
            except Exception as e:
                # Unsupported codec, password, corrupt file, ...: report it and
                # let patool try, since it may use a binary that handles it.
                print(f"  py7zr could not unpack it ({e}); trying pyunpack/patool...")

    from pyunpack import Archive  # lazy: only needed when py7zr can't do it
    Archive(archive_path).extractall(dest_dir)


def expand_archives(sources, extract_dir=EXTRACT_DIR):
    """
    Takes any mix of folders, archives and plain image files and returns a list
    of folders that contain the actual files. Archives are extracted into
    extract_dir (one subfolder each), and archives found inside folders or
    inside other archives are extracted too.

    Loose image files (``IMAGE_EXTENSIONS``) are staged into one shared
    subfolder of extract_dir, copied with collision-safe names, so every other
    stage keeps working on folders only. The same path passed twice is counted
    once, and anything that is neither a folder, an image nor an archive is
    reported and skipped.
    """
    folders, queue, seen = [], [], set()
    loose_dir = os.path.join(extract_dir, LOOSE_IMAGES_SUBDIR)
    loose, seen_images = [], set()

    def queue_archives_in(folder):
        for root, _dirs, filenames in os.walk(folder):
            for filename in filenames:
                if is_archive(filename):
                    queue.append(os.path.join(root, filename))

    def stage_loose_image(src):
        os.makedirs(loose_dir, exist_ok=True)
        stem, ext = os.path.splitext(os.path.basename(src))
        dest, k = os.path.join(loose_dir, os.path.basename(src)), 1
        while os.path.exists(dest):
            k += 1
            dest = os.path.join(loose_dir, f"{stem}_{k}{ext}")
        shutil.copyfile(src, dest)
        loose.append(dest)

    for src in sources:
        if os.path.isdir(src):
            folders.append(src)
            queue_archives_in(src)
            continue

        if is_archive(src):
            queue.append(src)  # deduplicated by the extraction loop's `seen` set
        elif is_image(src):
            key = os.path.abspath(src)
            if key in seen_images:
                continue
            seen_images.add(key)
            print(f"Copying {src}...")
            try:
                stage_loose_image(src)
            except OSError as e:
                print(f"Failed to copy {src}: {e}")
        else:
            print(f"Skipping {src} (not a folder or a supported archive)")

    if loose:
        print(f"  Staged {len(loose)} loose image(s) in {loose_dir}")
        folders.append(loose_dir)

    n = 0
    while queue:
        archive = queue.pop(0)
        key = os.path.abspath(archive)
        if key in seen:
            continue
        seen.add(key)

        n += 1
        stem = os.path.splitext(os.path.basename(archive))[0]
        dest = os.path.join(extract_dir, f"{n:03d}_{stem}")
        print(f"Extracting {archive}...")
        try:
            extract_archive(archive, dest)
        except Exception as e:
            print(f"Failed to extract {archive}: {e}")
            print("  .7z files need py7zr (pip install py7zr), or a 7-Zip program "
                  "(7z / 7zz / unar) on PATH for pyunpack/patool to call.")
            continue

        extracted = len(find_images(dest))
        print(f"  Extracted {extracted} image(s) to {dest}")
        folders.append(dest)
        queue_archives_in(dest)  # nested archives

    return folders


def crop_images(folders, output_dir=CROPPED_DIR, crop_box=CROP_BOX):
    """
    Prepares every image found under `folders` in output_dir (flat).
    Already-cropped strips matching the crop dimensions are kept unchanged.
    Duplicate filenames get a _2, _3... suffix instead of overwriting.
    Returns the list of cropped file paths.
    """
    os.makedirs(output_dir, exist_ok=True)
    cropped_paths = []

    for folder in folders:
        for img_path in find_images(folder):
            filename = os.path.basename(img_path)
            stem, ext = os.path.splitext(filename)
            out_path, k = os.path.join(output_dir, filename), 1
            while os.path.exists(out_path):
                k += 1
                out_path = os.path.join(output_dir, f"{stem}_{k}{ext}")
            try:
                with Image.open(img_path) as img:
                    expected_size = (crop_box[2] - crop_box[0],
                                     crop_box[3] - crop_box[1])
                    if img.size == expected_size:
                        prepared = img.copy()
                    elif img.width < crop_box[2] or img.height < crop_box[3]:
                        print(f"Failed to process {img_path}: image is {img.width}x{img.height}; "
                              f"crop requires at least {crop_box[2]}x{crop_box[3]}")
                        continue
                    else:
                        prepared = img.crop(crop_box)
                    prepared.save(out_path)
                cropped_paths.append(out_path)
            except Exception as e:
                print(f"Failed to process {img_path}: {e}")

    print(f"Prepared {len(cropped_paths)} images for counting.")
    return cropped_paths


# =============================================================================
# REPORTING + MANUAL EXTRAS
# =============================================================================

def print_totals(totals, title="Cumulative totals:"):
    """Prints totals in red, blue, yellow, green order (small then big)."""
    print(title)
    extras = [label for label in totals if label not in LABEL_ORDER]
    for label in LABEL_ORDER + sorted(extras):
        if label in totals:
            print(f"  {EMOJI.get(label, '⚪')} {label}: {totals[label]:,}")


def apply_extra_gems(totals, extras):
    """
    Adds manually entered quantities to totals. `extras` is
    {label: "1.5k"} (strings or ints). Blank / unreadable entries are skipped.
    No input() here, so a UI can call it directly.
    """
    totals = dict(totals)
    for label, value in extras.items():
        qty = value if isinstance(value, int) else parse_quantity(str(value))
        if qty:
            totals[label] = totals.get(label, 0) + qty
    return totals


def add_extra_gems(totals):
    """Command-line prompt for an extra quantity per gem type. Enter skips one."""
    print("Enter extra gems to add (press Enter to skip)\n")
    extras = {}

    for label in LABEL_ORDER:
        while True:
            text = input(f"{EMOJI[label]} {label}: ").strip()
            if text == "":
                break
            qty = parse_quantity(text)
            if qty == 0:
                print("  ❌ Couldn't read that, try again (e.g. 40, 1K, 4.1K).")
                continue
            extras[label] = qty
            print(f"  ✅ Added {qty:,}")
            break

    return apply_extra_gems(totals, extras)


# =============================================================================
# MAIN
# =============================================================================

def run_pipeline(sources, crop=True, debug=False, row_aware=False, auto_crop=False,
                 color_normalization="none"):
    """Everything except printing/prompting. Returns (totals, per_image).
    A UI can call this directly."""
    if crop and not row_aware and not auto_crop:
        reset_dir(EXTRACT_DIR)
        reset_dir(CROPPED_DIR)
        folders = expand_archives(sources, EXTRACT_DIR)
        paths = crop_images(folders, CROPPED_DIR)
    else:
        # Row-aware scans the full image height for a wrapped row, and
        # auto-crop locates the panel itself, so neither can run on a
        # pre-cropped strip.
        reset_dir(EXTRACT_DIR)
        folders = expand_archives(sources, EXTRACT_DIR)
        paths = [p for f in folders for p in find_images(f)]

    if not paths:
        print("No images found.")
        return {}, {}

    kwargs = dict(
        debug=debug,
        row_aware=row_aware,
        auto_crop=auto_crop,
        color_normalization=color_normalization,
    )
    if row_aware and not auto_crop and crop:
        # The fixed provider needs the production box's horizontal grid, but
        # it reads the rows from the full image, so do not pre-crop.
        kwargs["crop_box"] = CROP_BOX
    return cumulative_gem_count(paths, **kwargs)


def main(argv=None):
    """CLI entry point. In a notebook, call main(["/content/Screenshots.zip"])."""
    parser = argparse.ArgumentParser(description="Count gems from inventory screenshots.")
    parser.add_argument("sources", nargs="*",
                        help="One or more .png/.jpg/.jpeg/.bmp files, .zip/.7z "
                             "archives of them, and/or folders of them")
    parser.add_argument("--no-crop", action="store_true",
                        help="Images are already cropped; skip the crop step")
    parser.add_argument("--debug", action="store_true",
                        help=f"Print OCR details and save masks/OCR crops to {DEBUG_DIR}/")
    parser.add_argument("--no-extras", action="store_true",
                        help="Skip the manual 'add extra gems' prompt")
    parser.add_argument("--row-aware", action="store_true",
                        help="Count each quantity-pill row separately (wrapped dialogs)")
    parser.add_argument("--auto-crop", action="store_true",
                        help="Locate the dialog panel instead of using the fixed crop box")
    parser.add_argument("--color-normalization", choices=("none", "pill-neutral"),
                        default="none",
                        help="White-balance each strip from its quantity-pill band")
    in_notebook = "ipykernel" in sys.modules or "google.colab" in sys.modules
    if argv is None and in_notebook:
        # Colab/Jupyter inject their own args (e.g. `-f kernel.json`); ignore them all.
        args = parser.parse_args([])
    else:
        args = parser.parse_args(argv)

    if not args.sources:
        if in_notebook:
            print('In a notebook, pass your files explicitly, e.g.\n'
                  '    main(["/content/Screenshots.zip"])')
            return
        parser.error("give at least one image file, .zip/.7z file or folder")

    if args.row_aware and DETECTOR != "color":
        parser.error("--row-aware requires the colour detector")
    if args.row_aware and args.color_normalization != "none":
        parser.error("--row-aware requires --color-normalization none")
    if args.color_normalization != "none" and DETECTOR != "color":
        parser.error("--color-normalization requires the colour detector")
    if args.no_crop and args.auto_crop:
        parser.error("--auto-crop cannot be combined with --no-crop")

    totals, _per_image = run_pipeline(
        args.sources,
        crop=not args.no_crop,
        debug=args.debug,
        row_aware=args.row_aware,
        auto_crop=args.auto_crop,
        color_normalization=args.color_normalization,
    )
    print()
    print_totals(totals)

    if not args.no_extras:
        print()
        totals = add_extra_gems(totals)
        print()
        print_totals(totals, "Updated cumulative totals:")


if __name__ == "__main__":
    main()
