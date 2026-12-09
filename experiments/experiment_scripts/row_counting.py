"""Row-aware item counting for multi-row ("wrapped") gem dialogs.

This is an experiment module, not production counter code.

The shipped counter models a dialog as six equal columns in ONE strip: the
quantity pills are found in a band at fixed fractions of the strip height
(``find_occupied_slots``) and the gem tiles are read from the top
``GEM_ZONE_BOTTOM_FRAC`` of the same strip. When a dialog wraps its items onto
a second row, those fractions land on the wrong row, so every reading is off.

This module counts each quantity-pill row separately instead:

1. A geometry provider locates the per-item quantity pills and their rows.
   ``panel_detection.locate_items`` does it by finding the dialog panel;
   ``geometry_from_crop`` does it from the hard-coded crop box alone.
2. ``build_row_strips`` cuts one strip per row. Each strip spans the FULL six
   slot-wide grid width, so the equal-column division inside the strip lines up
   with the columns of the dialog, and only the row's vertical extent changes.
3. Each strip's occupied columns come straight from the row's pill boxes (the
   rows are left-aligned), so the fragile pill-band fractions are never used.
4. ``detect_gems_by_grid`` + OCR run per row, and the per-row inventories are
   summed by label.

Two geometry providers mean the same counter serves both segmentations: the
hard-coded 1920x1080 crop box, and the dialog panel found by the experiment
overlay. Only the horizontal grid (left, right, pitch) comes from the provider;
the rows are always measured from the pills themselves, so the crop box no
longer has to be tall enough to hold every row.

The orb is always the LAST item of the dialog in row-major order, and it moves
to the second row when the grid wraps (``phone_holodori_237``). It still drops
out on its own: it is an occupied pill without a confident, dominant gem
colour, which ``detect_gems_by_grid`` already reports and ignores. Nothing
excludes it by position, because a dialog without an orb would then lose a real
gem. ``ORB_IS_LAST_TILE`` is used only to tell an expected orb apart from a gem
whose colour was not recognised, so the second case warns instead of passing
silently.

Run it through the experiment runner::

    python -m experiments.experiment_scripts.run_counter_experiments \
        --images experiments/experiment_files/different_resolution/2048x921 \
        --ground-truth .../diff_res_ground_truth.json \
        --crop-mode panel --row-aware --color-normalization none

    # same counter, hard-coded 1080p geometry, no panel detection
    python -m experiments.experiment_scripts.run_counter_experiments \
        --images experiments/experiment_files/color_experiment_inputs/unfiltered \
        --ground-truth .../unfiltered_ground_truth.json \
        --crop-mode fixed --row-aware
"""

import cv2
import numpy as np

import cube_counter as cc
from experiments.experiment_scripts import panel_detection
from experiments.experiment_scripts.color_normalization import apply_color_gains


# The dialog lists every item left-to-right, top-to-bottom, and the Holomem orb
# is always the final item in that order. It can therefore sit at the end of a
# wrapped second row, not just in the last column of the first row.
ORB_IS_LAST_TILE = True


def _validate_bgr(img_bgr, name="image"):
    if img_bgr is None or img_bgr.ndim != 3 or img_bgr.shape[2] != 3:
        raise ValueError(f"{name} must be a three-channel BGR array")


def _local_column(box, grid_left, pitch):
    """Column index of a pill box, relative to the left edge of the grid."""
    return int(round((box[0] - grid_left) / pitch))


def geometry_from_crop(img_bgr, crop_box=None, num_slots=cc.NUM_SLOTS):
    """Hard-coded counterpart of ``panel_detection.locate_items``.

    The crop box supplies the horizontal grid (left, right and therefore the
    column pitch); only the ROWS are measured, by looking for quantity pills
    down the whole image height inside that horizontal span. The crop box
    therefore never has to be tall enough to contain a wrapped second row, and
    no dialog detection runs at all.

    Returns a dict with the same keys ``build_row_strips`` reads from
    ``locate_items`` (``crop_box``, ``rows``, ``geometry``), plus the pill
    diagnostics.
    """
    _validate_bgr(img_bgr)
    left, top, right, bottom = (int(value) for value in (crop_box or cc.CROP_BOX))
    height, width = img_bgr.shape[:2]
    left, right = max(left, 0), min(right, width)
    top, bottom = max(top, 0), min(bottom, height)
    if right <= left or bottom <= top:
        raise ValueError("Crop box is empty")

    pitch = (right - left) / float(num_slots)
    if pitch <= 0:
        raise ValueError("Item grid pitch must be positive")

    # Pill detection needs a neutral-white reference under a warm color cast.
    gains, normalization = panel_detection.estimate_neutral_gains(img_bgr)
    normalized = apply_color_gains(img_bgr, gains)
    candidates = list(panel_detection._iter_pill_candidates(
        normalized, (left, top, right, height)
    ))
    item_pills = panel_detection.select_item_pills(candidates)
    if not item_pills:
        raise ValueError("No item quantity pills found inside the crop box")
    rows = panel_detection.group_pill_rows(item_pills)

    # The crop box fixes row 0's tile: colour masks look at its top
    # GEM_ZONE_BOTTOM_FRAC, exactly as cube_counter.count_gems does, so a
    # single-row dialog keeps the production result. Later rows reuse that
    # height above their own pills, which is what makes a wrapped row count.
    crop_height = bottom - top
    if len(rows) > 1:
        # The crop box spans more than one row, so it no longer describes one
        # tile: size the tile from the column pitch instead, the way the panel
        # provider does, and let each tile end at its own pill.
        gem_height = int(round(panel_detection.TILE_HEIGHT_PER_SLOT * pitch))
        pill_gap = 0
    else:
        gem_height = int(round(crop_height * cc.GEM_ZONE_BOTTOM_FRAC))
        pill_gap = int(round(
            crop_height * (cc.PILL_ZONE_FRAC[0] - cc.GEM_ZONE_BOTTOM_FRAC)
        ))
    geometry = {
        "pitch": round(pitch, 2),
        "pill_width": int(np.median([box[2] for box in item_pills])),
        "pill_height": int(np.median([box[3] for box in item_pills])),
        "tile_height": gem_height,
        "gem_height": gem_height,
        "gem_gap": pill_gap,
        "row0_gem_top": top,
        "columns": num_slots,
        "source": "crop_box",
    }
    return {
        "crop_box": (left, top, right, bottom),
        "rows": rows,
        "geometry": geometry,
        "candidate_pills": candidates,
        "item_pills": item_pills,
        "normalization": normalization,
    }


def _gem_window(geometry, row_index, strip_top, strip_bottom, pill_top):
    """Vertical span of one row's gem tile, in image coordinates.

    By default it is a fraction of the strip (the panel provider). A provider
    that measures rows from pills also reports ``gem_height``/``gem_gap``/
    ``row0_gem_top``, which keeps row 0 identical to the fixed production crop
    and sizes later rows from that same tile height.
    """
    gem_height = geometry.get("gem_height")
    if not gem_height:
        # Truncation (not rounding) keeps this identical to the historical
        # ``strip[:int(height * GEM_ZONE_BOTTOM_FRAC)]`` crop.
        span = int((strip_bottom - strip_top) * cc.GEM_ZONE_BOTTOM_FRAC)
        return strip_top, strip_top + span

    gem_height = int(gem_height)
    if row_index == 0 and "row0_gem_top" in geometry:
        top = int(geometry["row0_gem_top"])
    else:
        top = int(pill_top) - int(geometry.get("gem_gap", 0)) - gem_height
    return top, top + gem_height


def build_row_strips(img_bgr, analysis, num_slots=cc.NUM_SLOTS):
    """Cut one full-width strip per quantity-pill row.

    ``analysis`` is the dict returned by ``panel_detection.locate_items`` or by
    ``geometry_from_crop``. Returns a list of dicts, top row first::

        {"row": 0,
         "box": (left, top, right, bottom),
         "strip": ndarray,            # image[top:bottom, left:right]
         "gem_box": (left, top, right, bottom),   # the gem tile, not the pills
         "columns": [0, 1, ...],      # occupied local columns, left-to-right
         "pills": [(x, y, w, h), ...]}

    The strip is always the full ``num_slots``-wide grid, so ``num_slots``
    equal columns inside it match the dialog's columns. Rows whose pills all
    fall outside the grid are dropped (a stray footer pill can do that), and a
    pill that maps outside the grid is reported instead of vanishing.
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
            if not 0 <= column < num_slots:
                print(
                    f"  WARNING: a quantity pill at x={int(box[0])} maps to column "
                    f"{column}, outside the {num_slots}-column grid; it is ignored "
                    "and the crop box or the column pitch may be wrong"
                )
                continue
            if column not in columns:
                columns.append(column)
        columns.sort()
        if not columns:
            continue

        pill_top = min(int(box[1]) for box in row)
        top = max(pill_top - tile_height, 0)
        bottom = min(max(int(box[1] + box[3]) for box in row), height)
        if bottom <= top:
            raise ValueError(f"Row {row_index} strip is empty")

        gem_top, gem_bottom = _gem_window(
            analysis["geometry"], row_index, top, bottom, pill_top
        )
        gem_top = max(gem_top, 0)
        gem_bottom = min(gem_bottom, height)
        if gem_bottom <= gem_top:
            raise ValueError(f"Row {row_index} gem window is empty")

        strips.append({
            "row": row_index,
            "box": (left, top, right, bottom),
            "strip": img_bgr[top:bottom, left:right],
            "gem_box": (left, gem_top, right, gem_bottom),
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


def _locate_items(img_bgr, num_slots, crop_mode, crop_box):
    """Pick the geometry provider for ``crop_mode``.

    ``"panel"`` uses the experiment overlay's dialog detection, ``"fixed"``
    keeps the hard-coded crop box's horizontal grid, and ``"none"`` treats the
    image itself as the item grid (already-cropped strips).
    """
    if crop_mode == "panel":
        return panel_detection.locate_items(img_bgr, num_slots=num_slots)
    if crop_mode == "fixed":
        return geometry_from_crop(img_bgr, crop_box=crop_box, num_slots=num_slots)
    if crop_mode == "none":
        height, width = img_bgr.shape[:2]
        return geometry_from_crop(
            img_bgr, crop_box=(0, 0, width, height), num_slots=num_slots
        )
    raise ValueError(f"Unknown row-aware crop mode: {crop_mode}")


def _report_missing_tiles(strips, unclassified_tiles):
    """Warn about pills that hold no gem colour, unless they are the orb.

    The orb is the final item in row-major order, so an unclassified final tile
    is expected and stays quiet. Any other unclassified tile is a gem that was
    detected but not classified, which ``detect_gems_by_grid`` already printed
    as INFO - this makes the loss explicit.
    """
    if not unclassified_tiles:
        return
    occupied = [(entry["row"], column)
                for entry in strips for column in entry["columns"]]
    last_tile = max(occupied) if occupied else None

    for tile in unclassified_tiles:
        if ORB_IS_LAST_TILE and tile == last_tile:
            continue
        print(
            f"  WARNING: row {tile[0]} column {tile[1]} has a quantity pill but no "
            f"dominant gem colour and is not the final tile ("
            f"{'the orb' if ORB_IS_LAST_TILE else 'unknown'}), "
            "so a gem may have been dropped"
        )


def count_gems_row_aware(image_path, num_slots=cc.NUM_SLOTS,
                         ocr_recognizer=None, ocr_preprocessor=None,
                         min_pct_threshold=cc.MIN_SLOT_PCT,
                         crop_mode="panel", crop_box=None):
    """Count every pill row of one screenshot and merge the result by label.

    ``crop_mode`` chooses the geometry provider:

    ``"panel"``  locate the dialog panel, then the pills (the experiment overlay)
    ``"fixed"``  use the hard-coded ``crop_box`` for the horizontal grid and
                 measure only the rows, so no panel detection runs
    ``"none"``   the image is already the item grid; use its full extent

    Returns ``(slots, inventory)`` like ``cc.count_gems``, except slot keys are
    ``(row, local_column)`` tuples so two rows cannot collide, and each slot
    dict carries its ``row``. Occupied slots without a confident gem colour
    are excluded from the inventory, exactly as in production: for the final
    tile that is the orb, and for any other tile it is a warning.
    """
    if num_slots < 1:
        raise ValueError("Number of slots must be positive")
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    analysis = _locate_items(img, num_slots, crop_mode, crop_box)
    strips = build_row_strips(img, analysis, num_slots=num_slots)
    slots = {}
    inventory = {}
    unclassified = []
    for entry in strips:
        strip = entry["strip"]
        left, gem_top, right, gem_bottom = entry["gem_box"]
        gem_zone = img[gem_top:gem_bottom, left:right]
        if gem_zone.size == 0:
            continue

        masks = cc.apply_color_thresholds(gem_zone)
        row_slots = cc.detect_gems_by_grid(
            masks,
            entry["columns"],
            min_pct_threshold=min_pct_threshold,
            num_slots=num_slots,
        )
        for column in entry["columns"]:
            if column not in row_slots:
                unclassified.append((entry["row"], column))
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

    _report_missing_tiles(strips, unclassified)
    return slots, inventory
