from types import SimpleNamespace

import cv2
import numpy as np
import pytest

import cube_counter as cc
from experiments.run_counter_experiments import (
    apply_counter_options,
    preprocess_quantity_crop,
    scale_crop_box,
    score_inventory,
)


def test_score_inventory_counts_exact_images_and_quantity_error():
    score = score_inventory(
        {"red small": 4, "blue big": 7},
        {"red small": 5, "green big": 2},
    )

    assert score["exact"] is False
    assert score["mismatched_labels"] == 3
    assert score["absolute_error"] == 10


def test_scale_crop_box_scales_coordinates_to_image_resolution():
    assert scale_crop_box(
        (363, 335, 1557, 560),
        image_size=(960, 540),
    ) == (182, 168, 778, 280)


def test_current_experiment_preprocessing_matches_shipped_preprocessing():
    img = np.random.default_rng(42).integers(
        0, 256, size=(225, 1194, 3), dtype=np.uint8
    )

    actual = preprocess_quantity_crop(img, 2, cc.NUM_SLOTS)
    expected = cc.preprocess_slot_text(img, 2, cc.NUM_SLOTS)

    assert cv2.norm(actual, expected, cv2.NORM_INF) == 0


def test_apply_counter_options_restores_production_strategies_after_failure():
    original = {
        name: getattr(cc, name)
        for name in (
            "DETECTOR",
            "get_tuned_gem_bounds",
            "find_occupied_slots",
            "classify_size",
            "OCR_ALLOWLIST",
        )
    }
    options = SimpleNamespace(
        detector="template",
        color_bounds="oct9-2019",
        occupancy="color",
        min_slot_pct=5.0,
        size_method="area",
        area_threshold=400,
        morphology="open-5",
        allowlist="0123456789.Il",
    )

    with pytest.raises(RuntimeError, match="experiment failed"):
        with apply_counter_options(options):
            assert cc.DETECTOR == "template"
            assert cc.OCR_ALLOWLIST == "0123456789.Il"
            assert cc.get_tuned_gem_bounds() == {
                "blue": [([95, 80, 80], [125, 255, 255])],
                "green": [([40, 100, 100], [80, 255, 255])],
                "yellow": [([12, 150, 120], [28, 255, 255])],
                "red": [([0, 150, 100], [10, 255, 255])],
            }
            raise RuntimeError("experiment failed")

    for name, value in original.items():
        assert getattr(cc, name) is value


def test_area_experiment_can_apply_historical_morphology():
    options = SimpleNamespace(
        detector="color",
        color_bounds="current",
        occupancy="pill",
        min_slot_pct=5.0,
        size_method="area",
        area_threshold=400,
        morphology="open-5",
        allowlist=cc.OCR_ALLOWLIST,
    )
    mask = np.zeros((40, 40), dtype=np.uint8)
    cv2.rectangle(mask, (10, 10), (29, 11), 255, -1)

    with apply_counter_options(options):
        _size, area = cc.classify_size(mask)

    assert area == 0
