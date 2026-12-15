from contextlib import nullcontext
import json
from types import SimpleNamespace

import cv2
import numpy as np
import pytest

import cube_counter as cc
import experiments.experiment_scripts.run_counter_experiments as runner
from experiments.experiment_scripts.run_counter_experiments import (
    apply_counter_options,
    preprocess_quantity_crop,
    scale_crop_box,
    score_inventory,
)


def test_score_inventory_counts_exact_images_and_quantity_error():
    score = score_inventory(
        prediction={"red small": 4, "blue big": 7},
        ground_truth={"red small": 5, "green big": 2},
    )

    assert score["exact"] is False
    assert score["mismatched_labels"] == 3
    assert score["absolute_error"] == 10
    assert score["mismatches"] == {
        "blue big": {"prediction": 7, "ground_truth": 0},
        "green big": {"prediction": 0, "ground_truth": 2},
        "red small": {"prediction": 4, "ground_truth": 5},
    }


def test_experiment_report_uses_ground_truth_and_prediction_keys(tmp_path, monkeypatch):
    ground_truth_path = tmp_path / "ground_truth.json"
    ground_truth = {"red small": 5}
    ground_truth_path.write_text(
        '{"per_image": {"sample.png": {"red small": 5}}}', encoding="utf-8"
    )
    options = runner.build_parser().parse_args([
        "--images", str(tmp_path),
        "--ground-truth", str(ground_truth_path),
    ])

    monkeypatch.setattr(runner.cc, "find_images", lambda _path: ["sample.png"])
    monkeypatch.setattr(runner, "build_recognizer", lambda _options: None)
    monkeypatch.setattr(runner, "build_preprocessor", lambda _options: None)
    monkeypatch.setattr(runner, "resolve_crop_box", lambda *args: None)
    monkeypatch.setattr(
        runner, "apply_counter_options", lambda *args, **kwargs: nullcontext(None)
    )
    monkeypatch.setattr(
        runner.cc, "count_gems", lambda *args, **kwargs: ([], {"red small": 4})
    )

    report = runner.run_experiment(options)
    result = report["results"][0]

    assert report["options"]["ground_truth"] == str(ground_truth_path)
    assert result["ground_truth"] == ground_truth
    assert result["prediction"] == {"red small": 4}
    assert "expected" not in result
    assert "actual" not in result
    assert result["score"]["mismatches"] == {
        "red small": {"prediction": 4, "ground_truth": 5}
    }
    assert report["summary"]["cpu_seconds"] >= 0
    assert report["summary"]["average_cpu_utilization_pct"] >= 0


def test_scale_crop_box_scales_coordinates_to_image_resolution():
    assert scale_crop_box(
        (363, 335, 1557, 560),
        image_size=(960, 540),
    ) == (182, 168, 778, 280)


def test_current_experiment_preprocessing_matches_shipped_preprocessing():
    img = np.random.default_rng(42).integers(
        0, 256, size=(225, 1194, 3), dtype=np.uint8
    )

    experiment_result = preprocess_quantity_crop(img, 2, cc.NUM_SLOTS)
    production_result = cc.preprocess_slot_text(img, 2, cc.NUM_SLOTS)

    assert cv2.norm(experiment_result, production_result, cv2.NORM_INF) == 0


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


def test_run_ocr_only_scores_slots_with_confidence(tmp_path, monkeypatch):
    slot_truth = {
        "per_image": {
            "sample.png": {
                "reviewed": True,
                "slots": {
                    "0": {"label": "red small", "quantity": 4100, "text": "4.1K"},
                    "1": {"label": "yellow small", "quantity": 1100, "text": "1.1K"},
                },
            },
            "draft.png": {
                "reviewed": False,
                "slots": {"0": {"label": "red small", "quantity": None, "text": None}},
            },
        }
    }
    truth_path = tmp_path / "slot_truth.json"
    truth_path.write_text(json.dumps(slot_truth), encoding="utf-8")

    monkeypatch.setattr(
        runner.cc, "find_images",
        lambda _path: ["sample.png", "draft.png"],
    )
    monkeypatch.setattr(runner.cv2, "imread",
                        lambda _path: np.zeros((225, 1194, 3), dtype=np.uint8))
    monkeypatch.setattr(
        runner.ocr_scoring, "detect_slot_labels",
        lambda *_args, **_kwargs: ({0: "red small", 1: "yellow small"}, [0, 1], []),
    )

    readings = {"0": ("4.1K", 0.95), "1": ("11K", 0.7)}

    def fake_recognizer(_options, with_confidence=False):
        assert with_confidence is True

        def recognize(image):
            return readings[recognize.slot]

        return recognize

    def fake_read_slot(_img, slot_index, _recognizer, _preprocessor):
        return readings[str(slot_index)]

    monkeypatch.setattr(runner, "build_recognizer", fake_recognizer)
    monkeypatch.setattr(runner, "build_preprocessor", lambda _options: None)
    monkeypatch.setattr(runner, "resolve_crop_box", lambda *_args: None)
    monkeypatch.setattr(runner, "_read_slot", fake_read_slot)
    monkeypatch.setattr(
        runner, "apply_counter_options", lambda *a, **k: nullcontext({})
    )

    options = runner.build_parser().parse_args([
        "--images", str(tmp_path),
        "--ground-truth", str(tmp_path / "gt.json"),
        "--engine", "onnxtr",
        "--preprocess", "tight",
        "--ocr-only",
        "--slot-ground-truth", str(truth_path),
    ])

    report = runner.run_ocr_only(options)
    summary = report["summary"]

    assert report["mode"] == "ocr-only"
    assert summary["scored_slots"] == 2
    assert summary["text_exact"] == 1
    assert summary["quantity_exact"] == 1
    assert summary["skipped_unreviewed"] == ["draft.png"]
    assert summary["mean_confidence"] == pytest.approx((0.95 + 0.7) / 2)
    assert summary["cpu_seconds"] >= 0
    assert summary["average_cpu_utilization_pct"] >= 0
    assert report["failures"][0]["raw_text"] == "11K"
    assert report["failures"][0]["expected_text"] == "1.1K"


def test_ocr_only_rejects_tesseract(tmp_path):
    with pytest.raises(SystemExit):
        runner.main([
            "--images", str(tmp_path),
            "--ground-truth", str(tmp_path / "gt.json"),
            "--engine", "tesseract",
            "--ocr-only",
        ])
