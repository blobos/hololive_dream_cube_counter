import json

import numpy as np
import pytest

import cube_counter as cc
from experiments.experiment_scripts import ocr_scoring


def test_display_text_matches_the_pill_rendering():
    assert ocr_scoring.display_text(5) == "5"
    assert ocr_scoring.display_text(100) == "100"
    assert ocr_scoring.display_text(325) == "325"
    assert ocr_scoring.display_text(1000) == "1K"
    assert ocr_scoring.display_text(1100) == "1.1K"
    assert ocr_scoring.display_text(1500) == "1.5K"
    assert ocr_scoring.display_text(4100) == "4.1K"
    assert ocr_scoring.display_text(4400) == "4.4K"


def test_display_text_rejects_negative_quantities():
    with pytest.raises(ValueError):
        ocr_scoring.display_text(-1)


def test_normalize_slot_text_keeps_real_digit_differences():
    assert ocr_scoring.normalize_slot_text(" 1 K ") == "1K"
    assert ocr_scoring.normalize_slot_text("1k") == "1K"
    assert ocr_scoring.normalize_slot_text(None) == ""
    # Formatting differences collapse; numeric differences must not.
    assert ocr_scoring.normalize_slot_text("1100") != ocr_scoring.normalize_slot_text("11K")


def test_score_slot_text_separates_formatting_from_wrong_digits():
    ground_truth = {"text": "1.1K", "quantity": 1100}

    correct = ocr_scoring.score_slot_text({"text": "1.1K"}, ground_truth)
    assert correct["text_exact"] and correct["quantity_exact"] and correct["parse_ok"]

    reformatted = ocr_scoring.score_slot_text({"text": "1100"}, ground_truth)
    assert reformatted["text_exact"] is False
    assert reformatted["quantity_exact"] is True
    assert reformatted["parse_ok"] is True

    wrong = ocr_scoring.score_slot_text({"text": "11K"}, ground_truth)
    assert wrong["text_exact"] is False
    assert wrong["quantity_exact"] is False
    assert wrong["parsed"] == 11000

    empty = ocr_scoring.score_slot_text({"text": ""}, ground_truth)
    assert empty["parse_ok"] is False
    assert empty["quantity_exact"] is False


def test_wrong_text_with_matching_end_to_end_total_still_fails_the_slot_score():
    """The whole point: 1000 read as '1K' keeps totals right but text wrong."""
    ground_truth = {"text": "1K", "quantity": 1000}
    reading = {"text": "1000"}

    assert cc.parse_quantity(reading["text"]) == ground_truth["quantity"]
    score = ocr_scoring.score_slot_text(reading, ground_truth)
    assert score["quantity_exact"] is True
    assert score["text_exact"] is False


def test_score_ocr_slots_aggregates_and_excludes_detection_misses():
    slot_truth = {
        "a.png": {
            "slots": {
                "0": {"label": "red small", "quantity": 4100, "text": "4.1K"},
                "1": {"label": "green small", "quantity": 100, "text": "100"},
            }
        },
    }
    results = [{
        "image": "a.png",
        "slots": {
            # slot 0 right, slot 1 misread, slot 2 unexpected, slot 3 missing
            "0": {"text": "4.1K", "confidence": 0.9},
            "1": {"text": "1OO", "confidence": 0.4},
            "2": {"text": "7", "confidence": 0.8},
        },
    }]

    summary, failures = ocr_scoring.score_ocr_slots(results, slot_truth)

    assert summary["scored_slots"] == 2
    assert summary["text_exact"] == 1
    assert summary["quantity_exact"] == 1
    assert summary["parse_ok"] == 2
    assert summary["unscored"] == {"missed_by_detection": 0, "unexpected_slots": 1}
    assert summary["mean_confidence"] == pytest.approx((0.9 + 0.4) / 2)
    assert [failure["slot"] for failure in failures] == ["1"]
    assert failures[0]["expected_text"] == "100"
    assert failures[0]["raw_text"] == "1OO"


def test_score_ocr_slots_reports_detection_misses_without_charging_ocr():
    slot_truth = {
        "a.png": {"slots": {
            "0": {"label": "red small", "quantity": 100, "text": "100"},
            "1": {"label": "blue big", "quantity": 50, "text": "50"},
        }},
    }
    results = [{"image": "a.png", "slots": {"0": {"text": "100"}}}]

    summary, failures = ocr_scoring.score_ocr_slots(results, slot_truth)

    assert summary["scored_slots"] == 1
    assert summary["text_exact"] == 1
    assert summary["unscored"]["missed_by_detection"] == 1
    assert failures == []


def _one_slot_image_dir(tmp_path):
    image = tmp_path / "strip.png"
    image.write_bytes(b"")
    return image


def _patch_images(monkeypatch, image_path):
    monkeypatch.setattr(ocr_scoring.cc, "find_images",
                        lambda _folder: [str(image_path)])
    monkeypatch.setattr(
        ocr_scoring.cv2, "imread",
        lambda _path: np.zeros((225, 1194, 3), dtype=np.uint8),
    )


def test_derive_slot_ground_truth_maps_slots_from_detection(tmp_path, monkeypatch):
    image_path = _one_slot_image_dir(tmp_path)
    _patch_images(monkeypatch, image_path)
    monkeypatch.setattr(
        ocr_scoring, "detect_slot_labels",
        lambda *_args, **_kwargs: ({0: "red small", 1: "green small"}, [0, 1], []),
    )

    payload, review = ocr_scoring.derive_slot_ground_truth(
        tmp_path, {"strip.png": {"red small": 4100, "green small": 100}}
    )

    entry = payload["per_image"]["strip.png"]
    assert review == []
    assert entry["reviewed"] is True
    assert entry["status"] == "derived"
    assert entry["slots"] == {
        "0": {"label": "red small", "quantity": 4100, "text": "4.1K"},
        "1": {"label": "green small", "quantity": 100, "text": "100"},
    }
    # The mapping stays auditable.
    assert entry["derivation"]["detected_labels"] == {
        "0": "red small", "1": "green small",
    }
    assert payload["derivation"]["uniqueness_requirement"]


def test_derive_slot_ground_truth_flags_duplicate_labels_for_review(
        tmp_path, monkeypatch):
    image_path = _one_slot_image_dir(tmp_path)
    _patch_images(monkeypatch, image_path)
    # Two slots of the same label cannot be split from one gem total.
    monkeypatch.setattr(
        ocr_scoring, "detect_slot_labels",
        lambda *_args, **_kwargs: ({0: "red small", 1: "red small"}, [0, 1], []),
    )

    payload, review = ocr_scoring.derive_slot_ground_truth(
        tmp_path, {"strip.png": {"red small": 4100}}
    )

    entry = payload["per_image"]["strip.png"]
    assert entry["reviewed"] is False
    assert entry["status"] == "detection_mismatch"
    assert all(slot["quantity"] is None for slot in entry["slots"].values())
    assert review[0]["reason"] == "detection_mismatch"


def test_derive_slot_ground_truth_flags_detection_mismatch_for_review(
        tmp_path, monkeypatch):
    image_path = _one_slot_image_dir(tmp_path)
    _patch_images(monkeypatch, image_path)
    monkeypatch.setattr(
        ocr_scoring, "detect_slot_labels",
        lambda *_args, **_kwargs: ({0: "blue big"}, [0], []),
    )

    _payload, review = ocr_scoring.derive_slot_ground_truth(
        tmp_path, {"strip.png": {"red small": 4100}}
    )

    assert review[0]["image"] == "strip.png"
    assert review[0]["detected_label_counts"] == {"blue big": 1}
    assert review[0]["expected_label_counts"] == {"red small": 1}


def test_written_slot_ground_truth_is_internally_consistent():
    payload = json.loads(
        ocr_scoring.DEFAULT_SLOT_GROUND_TRUTH.read_text(encoding="utf-8")
    )

    assert payload["per_image"], "the committed ground truth must not be empty"
    for name, entry in payload["per_image"].items():
        assert entry["reviewed"] is True, name
        expected = entry["derivation"]["expected_label_counts"]
        detected = entry["derivation"]["detected_label_counts"]
        assert detected == expected, name
        labels = [slot["label"] for slot in entry["slots"].values()]
        assert len(labels) == len(set(labels)), name
        assert len(labels) == sum(detected.values()), name
        for slot in entry["slots"].values():
            assert slot["text"] == ocr_scoring.display_text(slot["quantity"])