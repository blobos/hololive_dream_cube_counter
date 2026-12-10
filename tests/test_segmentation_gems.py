"""Pretrained segmentation models as HSV-mask replacements.

The pretrained networks are not downloaded here; these cover the mask plumbing
(largest-component selection, the HSV-vs-learned comparison bookkeeping, and the
summary maths) which is independent of any particular model. One integration
test runs a real model and skips when its weights are unavailable.
"""

import cv2
import numpy as np
import pytest

import cube_counter as cc
from experiments.experiment_scripts import segmentation_gems as sg
import experiments.experiment_scripts.run_segmentation_matrix as matrix


class TestLargestComponent:
    def test_keeps_the_bigger_of_two_blobs(self):
        mask = np.zeros((100, 100), dtype=np.uint8)
        mask[10:20, 10:20] = 255      # 100 px
        mask[50:80, 50:80] = 255      # 900 px

        kept = sg.largest_component(mask)

        assert kept[60, 60] == 255
        assert kept[15, 15] == 0

    def test_rejects_blobs_below_the_minimum_area(self):
        mask = np.zeros((100, 100), dtype=np.uint8)
        mask[10:13, 10:13] = 255      # 9 px

        assert not sg.largest_component(mask, min_area=400).any()

    def test_an_empty_mask_stays_empty(self):
        assert not sg.largest_component(np.zeros((50, 50), dtype=np.uint8)).any()


class TestHsvGemMaskForSlot:
    def test_picks_the_dominant_colour(self):
        # A green square in slot 0 of a six-slot zone.
        zone = np.zeros((100, 600, 3), dtype=np.uint8)
        zone[:, :100] = (80, 200, 80)

        colour, mask = matrix.hsv_gem_mask_for_slot(zone, 0)

        assert colour == "green"
        assert cv2.countNonZero(mask) > 0

    def test_returns_a_zero_mask_for_an_empty_slot(self):
        zone = np.zeros((100, 600, 3), dtype=np.uint8)

        _, mask = matrix.hsv_gem_mask_for_slot(zone, 0)

        assert cv2.countNonZero(mask) == 0


class TestSummarise:
    def _row(self, learned_pixels, agrees, seconds=0.01):
        return {"learned_pixels": learned_pixels, "size_agrees": agrees,
                "seconds": seconds}

    def test_counts_how_often_a_mask_was_produced(self):
        rows = [self._row(500, True), self._row(0, False), self._row(0, False)]

        summary = matrix.summarise(rows)

        assert summary["slots"] == 3
        assert summary["slots_with_a_mask"] == 1
        assert summary["slots_with_a_mask_pct"] == pytest.approx(33.3)

    def test_counts_agreement_over_all_slots_not_only_produced_masks(self):
        rows = [self._row(500, True), self._row(0, False)]

        summary = matrix.summarise(rows)

        assert summary["size_agreement"] == 1
        assert summary["size_agreement_pct"] == pytest.approx(50.0)

    def test_empty_input_is_safe(self):
        assert matrix.summarise([]) == {"slots": 0}


class TestSegmentSlotGem:
    def test_returns_a_mask_and_a_timing(self, monkeypatch):
        def fake_foreground(img_bgr, name, device="cpu", threshold=0.5):
            mask = np.zeros(img_bgr.shape[:2], dtype=np.uint8)
            mask[10:60, 10:60] = 255
            return mask, 0.0123

        monkeypatch.setattr(sg, "foreground_mask", fake_foreground)
        image = np.zeros((100, 600, 3), dtype=np.uint8)

        mask, seconds = sg.segment_slot_gem(image, 0, "fcn_resnet50")

        assert mask.shape == (int(100 * cc.GEM_ZONE_BOTTOM_FRAC), 100)
        assert seconds == pytest.approx(0.0123)

    def test_classify_slot_reports_solidity(self, monkeypatch):
        def fake_foreground(img_bgr, name, device="cpu", threshold=0.5):
            # A convex square is "small" under the shipped solidity rule.
            mask = np.zeros(img_bgr.shape[:2], dtype=np.uint8)
            mask[10:60, 10:60] = 255
            return mask, 0.01

        monkeypatch.setattr(sg, "foreground_mask", fake_foreground)
        image = np.zeros((100, 600, 3), dtype=np.uint8)

        size, solidity, _ = sg.classify_slot_by_segmentation(image, 0, "fcn_resnet50")

        assert size == "small"
        assert solidity >= cc.SIZE_SOLIDITY_THRESHOLD


@pytest.mark.slow
class TestSegmentationModelIntegration:
    """Runs a real pretrained model. Skipped when the weights are unavailable."""

    def test_produces_a_mask_of_the_right_shape(self):
        pytest.importorskip("torchvision")
        image = np.zeros((200, 600, 3), dtype=np.uint8)
        image[:, :] = (238, 240, 243)
        cv2.circle(image, (100, 100), 40, (80, 190, 80), thickness=-1)

        try:
            mask, seconds = sg.segment_slot_gem(
                image, 0, "deeplabv3_mobilenet_v3_large"
            )
        except RuntimeError as exc:       # pragma: no cover - depends on the machine
            pytest.skip(f"segmentation weights unavailable: {exc}")

        assert mask.shape == (int(200 * cc.GEM_ZONE_BOTTOM_FRAC), 100)
        assert mask.dtype == np.uint8
        assert seconds >= 0