"""
Gem / cube counter
==================
Reads gem inventory screenshots, detects which of the 6 slots hold a gem (and
its colour), OCRs the quantity printed under each gem, and sums everything up.

Standalone Gradio UI. The pipeline below is the notebook copy of
cube_counter.py (the CLI file is the source of truth), so keep the two in
sync when the counter changes; the CLI-only parts -- argparse, main() -- are
left out, and main() at the bottom launches the web UI.

Usage:
    python app.py                  # local + public *.gradio.live share link
    GRADIO_SHARE=0 python app.py   # local only, http://127.0.0.1:7860
    PORT=7861 python app.py        # pick a different port
"""

import os
import re
import shutil
import zipfile
from collections import Counter

# -----------------------------------------------------------------------------
# Share-link prerequisite (UI-only, not part of the copied pipeline)
# Gradio's share tunnel runs a helper binary cached in $HF_HOME/gradio/frpc. If
# that cache was written by another user (e.g. a past root run) the binary is
# not executable, app.launch(share=True) degrades to local-only, and you only
# see "Could not create share link". Point HF_HOME at a per-user cache in that
# case; gradio then downloads its own copy. This must run before gradio (and so
# huggingface_hub) is imported.
# -----------------------------------------------------------------------------
_hf_home = os.environ.get("HF_HOME") or os.path.expanduser("~/.cache/huggingface")
_frpc_dir = os.path.join(_hf_home, "gradio", "frpc")
if os.path.isdir(_frpc_dir) and not (os.access(_frpc_dir, os.W_OK) and os.access(_frpc_dir, os.X_OK)):
    os.environ["HF_HOME"] = os.path.expanduser("~/.cache/huggingface-share")

import cv2
import numpy as np
from PIL import Image

import cube_counter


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
        from rapidocr import RapidOCR  # lazy: the rest of the app runs without it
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


def ocr_slot_quantity(img_bgr, slot_index, num_slots=NUM_SLOTS):
    """Reads the quantity for one slot. Returns (count, raw_text, processed_img)."""
    processed = preprocess_slot_text(img_bgr, slot_index, num_slots)

    reader = get_reader()
    # Recognition-only: det and cls are off, so the whole crop is read as one
    # line. The slot crop above is already trimmed to the digits.
    output = reader(processed, use_det=False, use_cls=False, use_rec=True)
    raw_text = _reader_text(output)

    return parse_quantity(raw_text), raw_text, processed


def ocr_all_slots(img_bgr, slots, debug_dir=None, tag=""):
    """Adds a 'count' to every detected slot dict (in place) and returns it."""
    for slot_index, info in slots.items():
        count, raw_text, processed = ocr_slot_quantity(img_bgr, slot_index)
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


def count_gems(image_path, crop_box=None, min_pct_threshold=MIN_SLOT_PCT, debug=False):
    """
    Full pipeline for one screenshot.

    crop_box : optional (left, top, right, bottom) applied before processing
    debug    : if True, prints OCR results and saves masks + OCR crops to DEBUG_DIR

    Returns (slots, inventory), e.g. inventory = {"blue small": 40, "blue big": 1000, ...}
    """
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    if crop_box is not None:
        l, t, r, b = crop_box
        img = img[t:b, l:r]

    debug_dir = DEBUG_DIR if debug else None
    tag = os.path.splitext(os.path.basename(image_path))[0]

    # 1+2. Which slots contain a gem, and which one
    if debug:
        print(f"[debug] {tag}")
    if DETECTOR == "template":
        slots = detect_gems_by_template(img, verbose=debug)
    else:
        occupied = find_occupied_slots(img)
        gem_zone = img[:int(img.shape[0] * GEM_ZONE_BOTTOM_FRAC)]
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
    slots = ocr_all_slots(img, slots, debug_dir=debug_dir, tag=tag)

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
    if row_aware or auto_crop or color_normalization != "none":
        return cube_counter.run_pipeline(
            sources,
            crop=crop,
            debug=debug,
            row_aware=row_aware,
            auto_crop=auto_crop,
            color_normalization=color_normalization,
        )

    if crop:
        reset_dir(EXTRACT_DIR)
        reset_dir(CROPPED_DIR)
        folders = expand_archives(sources, EXTRACT_DIR)
        paths = crop_images(folders, CROPPED_DIR)
    else:
        reset_dir(EXTRACT_DIR)
        folders = expand_archives(sources, EXTRACT_DIR)
        paths = [p for f in folders for p in find_images(f)]

    if not paths:
        print("No images found.")
        return {}, {}
    return cumulative_gem_count(paths, debug=debug)


import base64
import html
import os

import gradio as gr


def _gem_icon_html(label, size=28):
    """Inline <img> for one gem label, or the old emoji fallback if the asset is missing."""
    uri = _GEM_ICON_URIS.get(label)
    if uri:
        return (f'<img src="{uri}" alt="{html.escape(label, quote=True)}" '
                f'title="{html.escape(label, quote=True)}" width="{size}" height="{size}" '
                f'style="width:{size}px;height:{size}px;object-fit:contain;display:inline-block;vertical-align:middle;" />')
    return f'<span aria-label="{html.escape(label, quote=True)}">{html.escape(EMOJI.get(label, ""))}</span>'


def _find_gem_icon(label):
    """Find assets/cube_images/<colour>_<size>.webp relative to this notebook/repo.

    Checks the current folder and its parents (a notebook opened from a
    subfolder still finds them), plus the Colab /content layout. Returns
    None when opened without the repo, so the UI falls back to emoji text.
    """
    colour, size = label.split()
    rel = os.path.join("assets", "cube_images", f"{colour}_{size}.webp")
    starts = []
    try:
        current = os.path.abspath(os.getcwd())
    except Exception:
        current = None
    if current:
        for _ in range(5):
            starts.append(current)
            parent = os.path.dirname(current)
            if parent == current:
                break
            current = parent
    starts.append("/content")
    for start in starts:
        candidate = os.path.join(start, rel)
        if os.path.isfile(candidate):
            return candidate
    return None


def _load_gem_icon_uris():
    """Cache base64 data URIs for the 8 gem icons; missing files stay absent."""
    uris = {}
    for label in LABEL_ORDER:
        path = _find_gem_icon(label)
        if path is None:
            continue
        try:
            with open(path, "rb") as f:
                uris[label] = "data:image/webp;base64," + base64.b64encode(f.read()).decode()
        except OSError:
            continue
    return uris


_GEM_ICON_URIS = _load_gem_icon_uris()


def to_rows(totals):
    """Totals dict -> paired rows [[colour, small, big], ...] in LABEL_ORDER order.

    Kept for compatibility; the UI itself shows to_table() HTML (a Dataframe
    cannot hold <img> cells). Colours with no counted gem are omitted.
    """
    totals = totals or {}
    rows = []
    for i in range(0, len(LABEL_ORDER), 2):
        small, big = LABEL_ORDER[i], LABEL_ORDER[i + 1]
        if small in totals or big in totals:
            rows.append([small.split()[0], totals.get(small, ""), totals.get(big, "")])
    return rows


def to_table(totals):
    """Totals dict -> compact 4-row HTML table, Small next to Big per colour.

    All four colours always appear; a gem the pipeline did not count shows
    as '-'. Empty totals render just the header row.
    """
    # (empty totals still render the header row below - handled there)
    head = ('<table style="width:100%;border-collapse:collapse;font-size:14px;">'
            '<tr><th style="border:1px solid #d9d9d3;padding:3px 8px;text-align:left;vertical-align:middle;"></th>'
            '<th style="border:1px solid #d9d9d3;padding:3px 8px;text-align:left;vertical-align:middle;">Small</th>'
            '<th style="border:1px solid #d9d9d3;padding:3px 8px;text-align:left;vertical-align:middle;">Big</th></tr>')
    if not totals:
        return head + "</table>"
    body = []
    for i in range(0, len(LABEL_ORDER), 2):
        small, big = LABEL_ORDER[i], LABEL_ORDER[i + 1]
        colour = small.split()[0]

        def cell(label):
            value = totals.get(label)
            if isinstance(value, (int, float)):
                text = f"{value:,}"
            elif value is None:
                text = "-"
            else:
                text = html.escape(str(value))
            return (f'<td style="border:1px solid #d9d9d3;padding:3px 8px;white-space:nowrap;vertical-align:middle;">'
                    f'{_gem_icon_html(label)} <span>{text}</span></td>')

        body.append(
            f'<tr><th scope="row" style="border:1px solid #d9d9d3;padding:3px 8px;'
            f'text-align:left;vertical-align:middle;text-transform:capitalize;">{html.escape(colour)}</th>'
            f'{cell(small)}{cell(big)}</tr>')
    return head + "".join(body) + "</table>"


def count(files, row_aware=False, auto_crop=False, color_normalization="none"):
    """Extract archives and stage loose images, count every screenshot,
    returning totals, table HTML, and status."""
    if not files:
        return {}, to_table({}), "Upload screenshots or a screenshot archive first."
    if row_aware and color_normalization != "none":
        return (
            {},
            to_table({}),
            "Row-aware counting cannot be combined with pill-neutral normalization. "
            "Set color normalization to none.",
        )
    paths = [getattr(f, "name", f) for f in files]
    totals, per_image = run_pipeline(
        paths,
        row_aware=row_aware,
        auto_crop=auto_crop,
        color_normalization=color_normalization,
    )
    if not per_image:
        status = "No screenshots were processed. Check the archive and the runtime output for errors."
    elif not totals:
        status = (
            f"Processed {len(per_image)} screenshot(s), but found no gems. "
            "Use 1920x1080 screenshots or already-cropped 1194x225 strips."
        )
    else:
        status = f"Counted gems from {len(per_image)} screenshot(s)."
    return totals, to_table(totals), status


def with_extras(totals, *extras):
    """Add the typed-in quantities to the counted totals.

    *extras arrive in LABEL_ORDER order (the visual pairing only changes
    where each box sits, never which label it feeds).
    """
    merged = apply_extra_gems(totals or {}, dict(zip(LABEL_ORDER, extras)))
    return to_table(merged)


with gr.Blocks() as app:
    totals_state = gr.State({})
    with gr.Row():
        with gr.Column(scale=1, min_width=0):
            count_btn = gr.Button("1. Count gems", variant="primary")
            gr.Markdown("Drag in screenshots (`.png`, `.jpg`, `.jpeg`, `.bmp`) "
                        "or `.zip` / `.7z` archives, one or many, then press "
                        "**1. Count gems**; add inventory gems below afterwards.",
                        container=False)
        with gr.Column(scale=1, min_width=0):
            files = gr.File(file_count="multiple",
                            file_types=[".zip", ".7z", ".png", ".jpg", ".jpeg", ".bmp"],
                            label="Screenshots or zips", height=140, scale=1, min_width=0)
    gr.Markdown("**Counting options**", container=False)
    with gr.Row():
        row_aware = gr.Checkbox(
            label="Row-aware counting",
            value=False,
            info="For dialogs where the gem row wraps onto a second line.",
        )
        auto_crop = gr.Checkbox(
            label="Auto-detect dialog panel",
            value=False,
            info="Find the panel instead of using the fixed 1080p crop.",
        )
        color_normalization = gr.Radio(
            choices=[
                ("None (default)", "none"),
                ("Pill-neutral (yellow filter)", "pill-neutral"),
            ],
            value="none",
            label="Color normalization",
            info="Pill-neutral requires the color detector and cannot be combined with row-aware counting.",
        )
    gr.Markdown("**Inventory gems** (optional - blank skips)",
                container=False)
    extras = []
    for i in range(0, len(LABEL_ORDER), 2):
        small, big = LABEL_ORDER[i], LABEL_ORDER[i + 1]
        with gr.Row(equal_height=True):
            for label in (small, big):
                with gr.Row(equal_height=True):
                    gr.HTML(_gem_icon_html(label), container=False,
                            scale=1, min_width=36, elem_classes=["gem-icon"])
                    box = gr.Textbox(label=label, placeholder="e.g. 1100 or 1.1k",
                                     show_label=False, scale=1, min_width=0)
                    extras.append(box)
    with gr.Row():
        gr.HTML("", container=False, scale=1, min_width=0)
        extras_btn = gr.Button("2. Add inventory gems", variant="primary",
                               scale=1, min_width=0)
        gr.HTML("", container=False, scale=1, min_width=0)
    table = gr.HTML(label="Totals", container=True, show_label=False, value=to_table({}),
                    scale=1, min_width=0)
    count_status = gr.Markdown()

    count_btn.click(
        count,
        [files, row_aware, auto_crop, color_normalization],
        [totals_state, table, count_status],
    )
    extras_btn.click(with_extras, [totals_state, *extras], table)

# Gradio 6 ignores scale=0 for a fixed-width icon column, so pin its width
# with two CSS rules instead (the only custom CSS in this UI).
_GEM_ICON_CSS = ".gem-icon{flex:0 0 40px !important;min-width:40px !important;}"


def main():
    """Launch the web UI. Share links need outbound access to gradio.live."""
    share = os.environ.get("GRADIO_SHARE", "1").strip().lower() not in ("0", "false", "no", "")
    port = int(os.environ.get("PORT", "7860"))
    # app.close() shuts the UI (and its share tunnel) down again.
    app.launch(share=share, debug=True, css=_GEM_ICON_CSS, server_port=port)


if __name__ == "__main__":
    main()
