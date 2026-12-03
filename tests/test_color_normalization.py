from types import SimpleNamespace

import cv2
import numpy as np
import pytest

import cube_counter as cc
from experiments.experiment_scripts.color_normalization import estimate_pill_reference, normalize_from_pill_band
from experiments.experiment_scripts.run_counter_experiments import apply_counter_options


def warm_strip(pill_color=(127, 179, 233)):
    strip = np.full((225, 1194, 3), (75, 75, 90), dtype=np.uint8)
    y0, y1 = (int(225 * fraction) for fraction in cc.PILL_ZONE_FRAC)
    cv2.rectangle(strip, (35, y0 + 5), (164, y1 - 5), pill_color, -1)
    return strip


def test_pill_reference_uses_the_bright_quantity_band():
    assert estimate_pill_reference(warm_strip()) == (127.0, 179.0, 233.0)


def test_pill_reference_fails_when_the_quantity_band_has_no_reference():
    strip = np.full((225, 1194, 3), (75, 75, 90), dtype=np.uint8)

    with pytest.raises(ValueError, match="quantity-pill reference"):
        estimate_pill_reference(strip)


def test_normalization_maps_warm_pill_to_the_filter_off_reference():
    corrected, report = normalize_from_pill_band(warm_strip())
    y0, y1 = (int(225 * fraction) for fraction in cc.PILL_ZONE_FRAC)
    pill = corrected[y0 + 5:y1 - 4, 35:165]

    assert np.median(pill, axis=(0, 1)).tolist() == [238.0, 233.0, 233.0]
    assert report["reference_bgr"] == [127.0, 179.0, 233.0]
    assert report["gains"] == pytest.approx([238 / 127, 233 / 179, 1.0])


def test_unfiltered_quantity_band_needs_only_a_near_identity_adjustment():
    corrected, report = normalize_from_pill_band(warm_strip((238, 233, 233)))

    assert np.array_equal(corrected, warm_strip((238, 233, 233)))
    assert report["gains"] == pytest.approx([1.0, 1.0, 1.0])


def test_experiment_normalizes_pills_and_gems_before_detection():
    strip = warm_strip()
    y0, y1 = (int(225 * fraction) for fraction in cc.PILL_ZONE_FRAC)
    cv2.rectangle(strip, (35, y0 + 5), (164, y1 - 5), (127, 179, 233), -1)
    cv2.rectangle(strip, (234, y0 + 5), (363, y1 - 5), (127, 179, 233), -1)

    clean_green = cv2.cvtColor(
        np.uint8([[[80, 200, 220]]]), cv2.COLOR_HSV2BGR
    )[0, 0].astype(np.float32)
    warm_green = clean_green * np.array([127 / 238, 179 / 233, 1])
    gem_height = int(strip.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)
    cv2.rectangle(
        strip, (60, 25), (140, gem_height - 10),
        tuple(int(value) for value in warm_green), -1,
    )

    options = SimpleNamespace(
        detector="color",
        color_bounds="current",
        occupancy="pill",
        min_slot_pct=cc.MIN_SLOT_PCT,
        size_method="solidity",
        area_threshold=400,
        morphology="current",
        allowlist=cc.OCR_ALLOWLIST,
        color_normalization="pill-neutral",
    )

    assert cc.find_occupied_slots(strip) == []
    with apply_counter_options(options):
        assert cc.find_occupied_slots(strip) == [0, 1]
        masks = cc.apply_color_thresholds(strip[:gem_height])
        slots = cc.detect_gems_by_grid(masks, [0])

    assert slots[0]["label"] == "green small"


def test_missing_pill_reference_fails_without_leaving_patched_counter_functions():
    options = SimpleNamespace(
        detector="color",
        color_bounds="current",
        occupancy="pill",
        min_slot_pct=cc.MIN_SLOT_PCT,
        size_method="solidity",
        area_threshold=400,
        morphology="current",
        allowlist=cc.OCR_ALLOWLIST,
        color_normalization="pill-neutral",
    )
    original_find = cc.find_occupied_slots
    original_thresholds = cc.apply_color_thresholds

    with pytest.raises(RuntimeError, match="Could not normalize color in empty.png"):
        with apply_counter_options(options, image_name="empty.png"):
            cc.find_occupied_slots(np.full((225, 1194, 3), 75, dtype=np.uint8))

    assert cc.find_occupied_slots is original_find
    assert cc.apply_color_thresholds is original_thresholds
