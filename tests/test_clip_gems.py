"""CLIP gem classification as a fourth framework family.

The model itself is not loaded here: these tests cover the prompt construction,
the tile crop, and the score-to-slot logic, which is where the bugs live. The
one integration test at the bottom is skipped unless CLIP is available locally.
"""

import importlib.util

import cv2
import numpy as np
import pytest

import cube_counter as cc
from experiments.experiment_scripts import clip_gems as clip


class TestPrompts:
    def test_every_label_gets_every_template(self):
        labels, texts, mapping = clip.build_prompts()

        assert len(labels) == len(cc.LABEL_ORDER)
        expected = len(labels) * len(clip.PROMPT_TEMPLATES) + len(clip.NEGATIVE_PROMPTS)
        assert len(texts) == expected
        assert len(mapping) == expected

    def test_prompt_mapping_points_back_at_its_label(self):
        labels, texts, mapping = clip.build_prompts()

        for index, label in enumerate(labels):
            positions = np.nonzero(mapping == index)[0]
            assert len(positions) == len(clip.PROMPT_TEMPLATES)
            colour = label.split()[0]
            assert all(colour in texts[p] for p in positions)

    def test_negative_prompts_get_their_own_index(self):
        labels, texts, mapping = clip.build_prompts()

        negative_index = len(labels)
        negative_positions = mapping == negative_index
        assert negative_positions.sum() == len(clip.NEGATIVE_PROMPTS)
        for position in np.nonzero(negative_positions)[0]:
            assert texts[position] in clip.NEGATIVE_PROMPTS

    def test_labels_follow_the_production_output_order(self):
        labels, _, _ = clip.build_prompts()

        assert labels == list(cc.LABEL_ORDER)


class TestSlotTile:
    def test_crop_cuts_the_named_slot(self):
        image = np.zeros((100, 600, 3), dtype=np.uint8)
        image[:, 200:300] = 255       # slot 2

        tile = clip.slot_tile(image, 2)

        assert tile.shape == (int(100 * cc.GEM_ZONE_BOTTOM_FRAC), 100, 3)
        assert tile.mean() > 200

    def test_crop_excludes_the_quantity_pill_below(self):
        image = np.zeros((100, 600, 3), dtype=np.uint8)
        image[80:, :] = 255           # only the bottom 20% is bright

        tile = clip.slot_tile(image, 0)

        assert tile.mean() == 0, "the pill band must be cropped away"

    def test_rejects_a_slot_outside_the_image(self):
        image = np.zeros((100, 600, 3), dtype=np.uint8)

        tile = clip.slot_tile(image, 9)

        assert tile.size == 0


class FakeClassifier(clip.ClipGemClassifier):
    """A classifier with the model swapped for a fixed score table."""

    def __init__(self, score_table):
        self.labels, self._texts, self._prompt_index = clip.build_prompts()
        self._score_table = score_table

    def _label_scores(self, image_features):
        import torch
        return torch.as_tensor(self._score_table, dtype=torch.float32)


# CLIP is an experiment-only, PyTorch-backed detector. The shipped counter has
# no torch dependency, so a torch-free install skips these instead of failing.
_needs_torch = pytest.mark.skipif(
    importlib.util.find_spec("torch") is None,
    reason="CLIP tests need PyTorch, which the shipped counter does not use",
)


@_needs_torch
class TestClassify:
    def _scores(self, per_slot_winner, confidence, num_labels=None):
        """Builds a label x slot score table with one winner per slot."""
        num_labels = num_labels or len(cc.LABEL_ORDER) + 1
        table = np.full((num_labels, len(per_slot_winner)), 0.01, dtype=np.float32)
        for column, winner in enumerate(per_slot_winner):
            table[winner, column] = confidence
        return table

    def test_reads_the_winning_label(self, monkeypatch):
        winner = cc.LABEL_ORDER.index("green small")
        classifier = FakeClassifier(self._scores([winner], 0.9))
        monkeypatch.setattr(
            clip.ClipGemClassifier, "_embed_images",
            lambda self, images: np.zeros((len(images), 4), dtype=np.float32),
        )

        slots = classifier.classify(np.zeros((100, 600, 3), dtype=np.uint8), [3])

        assert slots[3]["label"] == "green small"
        assert slots[3]["color"] == "green"
        assert slots[3]["size"] == "small"
        assert slots[3]["score"] == pytest.approx(0.9, abs=1e-3)

    def test_rejects_a_slot_whose_best_label_is_the_negative_class(self, monkeypatch):
        negative_index = len(cc.LABEL_ORDER)
        classifier = FakeClassifier(self._scores([negative_index], 0.9))
        monkeypatch.setattr(
            clip.ClipGemClassifier, "_embed_images",
            lambda self, images: np.zeros((len(images), 4), dtype=np.float32),
        )

        slots = classifier.classify(np.zeros((100, 600, 3), dtype=np.uint8), [0])

        assert slots == {}

    def test_honours_the_minimum_score(self, monkeypatch):
        winner = cc.LABEL_ORDER.index("red big")
        classifier = FakeClassifier(self._scores([winner], 0.3))
        monkeypatch.setattr(
            clip.ClipGemClassifier, "_embed_images",
            lambda self, images: np.zeros((len(images), 4), dtype=np.float32),
        )
        image = np.zeros((100, 600, 3), dtype=np.uint8)

        assert classifier.classify(image, [0], min_score=0.5) == {}
        assert 0 in classifier.classify(image, [0], min_score=0.2)

    def test_empty_slot_list_returns_nothing(self):
        classifier = FakeClassifier(np.zeros((9, 0), dtype=np.float32))

        assert classifier.classify(np.zeros((100, 600, 3), dtype=np.uint8), []) == {}


@_needs_torch
class TestDetectGemsByClip:
    def test_reports_the_rejected_slot_when_verbose(self, monkeypatch, capsys):
        monkeypatch.setattr(clip, "get_classifier", lambda: FakeClassifier(
            np.array([[0.01]] * 8 + [[0.99]], dtype=np.float32)
        ))
        monkeypatch.setattr(
            clip.ClipGemClassifier, "_embed_images",
            lambda self, images: np.zeros((len(images), 4), dtype=np.float32),
        )

        slots = clip.detect_gems_by_clip(
            np.zeros((100, 600, 3), dtype=np.uint8), slot_indices=[0], verbose=True
        )

        assert slots == {}
        assert "no confident CLIP label" in capsys.readouterr().out


@pytest.fixture(scope="module")
def clip_classifier():
    pytest.importorskip("transformers")
    try:
        return clip.ClipGemClassifier()
    except Exception as exc:      # pragma: no cover - depends on the machine
        pytest.skip(f"CLIP weights unavailable: {exc}")


@pytest.mark.slow
class TestClipModelIntegration:
    """Runs the real model. Skipped when the weights are not available."""

    def test_classifies_a_drawn_gem(self, clip_classifier):
        # A saturated green diamond on a pale tile, drawn to resemble a gem icon.
        image = np.zeros((200, 1200, 3), dtype=np.uint8)
        image[:, :] = (238, 240, 243)
        for slot in range(6):
            centre = (slot * 200 + 100, 100)
            points = np.array([
                [centre[0], centre[1] - 55],
                [centre[0] + 55, centre[1]],
                [centre[0], centre[1] + 55],
                [centre[0] - 55, centre[1]],
            ], dtype=np.int32)
            cv2.fillPoly(image, [points], (80, 190, 80))

        slots = clip_classifier.classify(image, [0])

        assert 0 in slots
        assert slots[0]["color"] == "green"