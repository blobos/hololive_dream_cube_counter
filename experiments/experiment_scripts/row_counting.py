"""Row-aware item counting for multi-row ("wrapped") gem dialogs.

This is an experiment module, not production counter code.

The shipped counter models a dialog as six equal columns in ONE strip: the
quantity pills are found in a band at fixed fractions of the strip height
(``find_occupied_slots``) and the gem tiles are read from the top
``GEM_ZONE_BOTTOM_FRAC`` of the same strip. When a dialog wraps its items onto
a second row, those fractions land on the wrong row, so every reading is off.

This module counts each quantity-pill row separately instead:

1. ``panel_detection.locate_items`` finds the panel, the per-item quantity
   pills and their rows (plus the item-grid geometry).
2. ``build_row_strips`` cuts one strip per row. Each strip spans the FULL six
   slot-wide grid width, so the equal-column division inside the strip lines up
   with the columns of the dialog, and only the row's vertical extent changes.
3. Each strip's occupied columns come straight from the row's pill boxes (the
   rows are left-aligned), so the fragile pill-band fractions are never used.
4. ``detect_gems_by_grid`` + OCR run per row, and the per-row inventories are
   summed by label.

The orb still drops out on its own: it is an occupied pill without a
confident, dominant gem colour, which ``detect_gems_by_grid`` already reports
and ignores.

Run it through the experiment runner::

    python -m experiments.experiment_scripts.run_counter_experiments \
        --images experiments/experiment_files/different_resolution/2048x921 \
        --ground-truth .../diff_res_ground_truth.json \
        --crop-mode panel --row-aware --color-normalization none
"""

import cv2

import cube_counter as cc
from experiments.experiment_scripts import panel_detection


def _validate_bgr(img_bgr, name="image"):
    if img_bgr is None or img_bgr.ndim != 3 or img_bgr.shape[2] != 3:
        raise ValueError(f"{name} must be a three-channel BGR array")


def _local_column(box, grid_left, pitch):
    """Column index of a pill box, relative to the left edge of the grid."""
    return int(round((box[0] - grid_left) / pitch))


def build_row_strips(img_bgr, analysis, num_slots=cc.NUM_SLOTS):
    """Cut one full-width strip per quantity-pill row.

    ``analysis`` is the dict returned by ``panel_detection.locate_items``.
    Returns a list of dicts, top row first::

        {"row": 0,
         "box": (left, top, right, bottom),
         "strip": ndarray,            # image[top:bottom, left:right]
         "columns": [0, 1, ...],      # occupied local columns, left-to-right
         "pills": [(x, y, w, h), ...]}

    The strip is always the full ``num_slots``-wide grid, so ``num_slots``
    equal columns inside it match the dialog's columns. Rows whose pills all
    fall outside the grid are dropped (a stray footer pill can do that).
    """
    _validate_bgr(img_bgr)
    rows = analysis.get("rows") or []
    if not rows:
        raise ValueError("No item rows to build strips from")

    height, width = img_bgr.shape[:2]
    grid_left, _, grid_right, _ = analysis["crop_box"]
    pitch = float(analysis["geometry"]["pitch"])
    tile_height = int(analysis["geometry"]["tile_height"])
    if pitch <= 0:
        raise ValueError("Item grid pitch must be positive")

    left = min(max(int(grid_left), 0), width)
    right = min(max(int(grid_right), 0), width)
    if right <= left:
        raise ValueError("Item grid crop is empty")

    strips = []
    for row_index, row in enumerate(rows):
        if not row:
            continue
        columns = []
        for box in row:
            column = _local_column(box, left, pitch)
            if 0 <= column < num_slots and column not in columns:
                columns.append(column)
        columns.sort()
        if not columns:
            continue

        top = max(min(int(box[1]) for box in row) - tile_height, 0)
        bottom = min(max(int(box[1] + box[3]) for box in row), height)
        if bottom <= top:
            raise ValueError(f"Row {row_index} strip is empty")

        strips.append({
            "row": row_index,
            "box": (left, top, right, bottom),
            "strip": img_bgr[top:bottom, left:right],
            "columns": columns,
            "pills": [tuple(int(value) for value in box) for box in row],
        })
    return strips


def _ocr_row_slots(strip, slots, num_slots=cc.NUM_SLOTS,
                   ocr_recognizer=None, ocr_preprocessor=None):
    """Add a 'count' to every slot of one row strip.

    Same job as ``cc.ocr_all_slots``, but forwards ``num_slots``; the
    production helper always uses its default and cannot describe a strip with
    a different column count.
    """
    for slot_index, info in slots.items():
        count, _raw_text, _processed = cc.ocr_slot_quantity(
            strip,
            slot_index,
            num_slots=num_slots,
            ocr_recognizer=ocr_recognizer,
            ocr_preprocessor=ocr_preprocessor,
        )
        info["count"] = count
    return slots


def count_gems_row_aware(image_path, num_slots=cc.NUM_SLOTS,
                         ocr_recognizer=None, ocr_preprocessor=None,
                         min_pct_threshold=cc.MIN_SLOT_PCT):
    """Count every pill row of one screenshot and merge the result by label.

    Returns ``(slots, inventory)`` like ``cc.count_gems``, except slot keys are
    ``(row, local_column)`` tuples so two rows cannot collide, and each slot
    dict carries its ``row``. Occupied slots without a confident gem colour
    (the orb) are excluded from the inventory, exactly as in production.
    """
    if num_slots < 1:
        raise ValueError("Number of slots must be positive")
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    analysis = panel_detection.locate_items(img, num_slots=num_slots)
    slots = {}
    inventory = {}
    for entry in build_row_strips(img, analysis, num_slots=num_slots):
        strip = entry["strip"]
        gem_zone = strip[:int(strip.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)]
        if gem_zone.size == 0:
            continue

        masks = cc.apply_color_thresholds(gem_zone)
        row_slots = cc.detect_gems_by_grid(
            masks,
            entry["columns"],
            min_pct_threshold=min_pct_threshold,
            num_slots=num_slots,
        )
        row_slots = _ocr_row_slots(
            strip,
            row_slots,
            num_slots=num_slots,
            ocr_recognizer=ocr_recognizer,
            ocr_preprocessor=ocr_preprocessor,
        )
        row_slots, row_inventory = cc.build_inventory(row_slots)

        for column, info in row_slots.items():
            info["row"] = entry["row"]
            slots[(entry["row"], column)] = info
        for label, quantity in row_inventory.items():
            inventory[label] = inventory.get(label, 0) + quantity

    return slots, inventory