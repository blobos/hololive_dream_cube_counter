"""HSV bound sampling from labelled gem tiles.

The fixtures here are drawn in code so the tests stay fast and never depend on
the user's screenshots. Each renders a gem on a pale rounded tile with the game
background visible behind the tile's corners, which is the case that made a
plain "largest saturated blob" fail: the gem and the background merge into one
component.
"""

import cv2
import numpy as np
import pytest

from experiments.experiment_scripts import hsv_sampling as sampling


TILE_BGR = (240, 242, 245)
BACKGROUND_BGR = (90, 200, 90)     # the green level behind the tile's corners


def draw_gem_tile(gem_bgr, tile_size=(157, 199), background_bgr=BACKGROUND_BGR,
                  corner_radius=28):
    """Renders a gem on a pale rounded tile over a saturated background."""
    height, width = tile_size
    image = np.zeros((height, width, 3), dtype=np.uint8)
    image[:, :] = background_bgr

    centre = (width // 2, height // 2)
    cv2.rectangle(
        image,
        (corner_radius // 2, corner_radius // 2),
        (width - corner_radius // 2, height - corner_radius // 2),
        TILE_BGR,
        thickness=-1,
    )

    # A diamond, small enough to stay inside the tile.
    radius = min(width, height) // 3
    points = np.array([
        [centre[0], centre[1] - radius],
        [centre[0] + radius, centre[1]],
        [centre[0], centre[1] + radius],
        [centre[0] - radius, centre[1]],
    ], dtype=np.int32)
    cv2.fillPoly(image, [points], gem_bgr)
    return image


def draw_gem_strip(gem_bgr, slot_size=(157, 199), background_bgr=BACKGROUND_BGR,
                   corner_radius=28, num_slots=6):
    """Renders a full six-slot strip with one gem in the first slot.

    The measurement code slices a strip into ``NUM_SLOTS`` equal columns, so a
    fixture has to be a strip, not a lone tile.
    """
    slot_height, slot_width = slot_size
    tile = draw_gem_tile(
        gem_bgr,
        tile_size=slot_size,
        background_bgr=background_bgr,
        corner_radius=corner_radius,
    )
    strip = np.zeros((slot_height, slot_width * num_slots, 3), dtype=np.uint8)
    strip[:, :] = background_bgr
    strip[:, :slot_width] = tile
    return strip, strip[:, :slot_width]


def gem_tile_hsv_of(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2HSV)


class TestTileMask:
    def test_finds_the_pale_tile(self):
        image = draw_gem_tile((80, 200, 80))
        mask = sampling.tile_mask(gem_tile_hsv_of(image))

        assert mask is not None
        height, width = mask.shape
        centre = (width // 2, height // 2)
        assert mask[centre[1], centre[0]] > 0, "tile centre must be inside the mask"

    def test_rejects_a_tile_that_is_too_small(self):
        image = np.zeros((20, 20, 3), dtype=np.uint8)
        image[:, :] = BACKGROUND_BGR

        assert sampling.tile_mask(gem_tile_hsv_of(image)) is None


class TestGemBlobMask:
    def test_excludes_the_background_behind_the_tile_corners(self):
        # The background is deliberately the same hue family as the gem, which is
        # what defeats a plain connected-component search.
        image = draw_gem_tile((80, 200, 80))
        hsv = gem_tile_hsv_of(image)
        mask = sampling.gem_blob_mask(hsv)

        assert mask is not None
        corner = (2, 2)
        assert mask[corner[1], corner[0]] == 0, "background corner must not be sampled"

    def test_keeps_the_gem_pixels(self):
        image = draw_gem_tile((80, 200, 80))
        hsv = gem_tile_hsv_of(image)
        mask = sampling.gem_blob_mask(hsv)

        assert mask is not None
        assert (mask > 0).sum() > 200

        hues = hsv[..., 0][mask > 0]
        assert np.median(hues) == pytest.approx(np.median(
            hsv[..., 0][sampling.gem_blob_mask(hsv) > 0]
        ))

    def test_distinguishes_two_gem_colours(self):
        green, _ = draw_gem_strip((80, 200, 80))
        blue, _ = draw_gem_strip((200, 120, 60))

        green_hsv = sampling.gem_tile_hsv(green, 0)
        blue_hsv = sampling.gem_tile_hsv(blue, 0)
        green_mask = sampling.gem_blob_mask(green_hsv)
        blue_mask = sampling.gem_blob_mask(blue_hsv)
        assert green_mask is not None and blue_mask is not None

        green_hue = np.median(green_hsv[..., 0][green_mask > 0])
        blue_hue = np.median(blue_hsv[..., 0][blue_mask > 0])
        assert blue_hue > green_hue, "a blue gem must sit at a higher hue than a green one"

    def test_returns_none_without_a_gem(self):
        blank = np.zeros((157, 199, 3), dtype=np.uint8)
        blank[:, :] = TILE_BGR

        assert sampling.gem_blob_mask(gem_tile_hsv_of(blank)) is None


class TestSummariseClass:
    def test_reports_percentiles_and_a_circular_hue_centre(self):
        pixels = np.array([[100, 200, 200], [105, 210, 210], [110, 190, 195]],
                          dtype=np.uint8)
        summary = sampling.summarise_class([pixels])

        assert summary["pixels"] == 3
        assert summary["slots"] == 1
        assert summary["hue_center"] == pytest.approx(105, abs=1.5)
        assert summary["percentiles"]["s"]["50"] == pytest.approx(200)

    def test_hue_centre_respects_the_wrap(self):
        # 178 and 2 are adjacent on OpenCV's hue circle, so the centre is 0 not 90.
        pixels = np.array([[178, 200, 200], [2, 200, 200]], dtype=np.uint8)
        summary = sampling.summarise_class([pixels])

        assert summary["hue_center"] < 5 or summary["hue_center"] > 175


class TestSuggestBounds:
    def test_a_non_wrapping_range_is_a_single_band(self):
        pixels = np.array([[100, 200, 200], [104, 210, 205], [108, 190, 210]],
                          dtype=np.uint8)
        suggestion = sampling.suggest_bounds(sampling.summarise_class([pixels]))

        assert suggestion["wraps"] is False
        assert len(suggestion["bands"]) == 1

    def test_a_wrapping_range_splits_into_two_bands(self):
        pixels = np.array([[176, 200, 200], [178, 200, 200], [2, 200, 200],
                           [4, 200, 200]], dtype=np.uint8)
        suggestion = sampling.suggest_bounds(sampling.summarise_class([pixels]))

        assert suggestion["wraps"] is True
        assert len(suggestion["bands"]) == 2


class TestCoverage:
    def test_counts_pixels_inside_the_bands(self):
        pixels = np.array([[100, 200, 200], [100, 50, 200]], dtype=np.uint8)
        bands = [([90, 150, 150], [110, 255, 255])]

        assert sampling.coverage(pixels, bands) == pytest.approx(0.5)

    def test_empty_input_is_fully_covered(self):
        assert sampling.coverage(np.empty((0, 3), dtype=np.uint8), []) == 1.0


class TestBuildReport:
    def test_reports_measured_bounds_for_a_labelled_tile(self, tmp_path):
        strip, _ = draw_gem_strip((80, 200, 80))
        cv2.imwrite(str(tmp_path / "shot.png"), strip)

        truth = {
            "per_image": {
                "shot.png": {
                    "slots": {"0": {"label": "green small", "quantity": 100,
                                    "text": "100"}},
                }
            }
        }
        import json
        truth_path = tmp_path / "slot_gt.json"
        truth_path.write_text(json.dumps(truth))

        report = sampling.build_report(tmp_path, truth_path)

        assert "green small" in report["classes"]
        assert report["classes"]["green small"]["slots"] == 1
        assert report["missing_images"] == []

    def test_records_images_it_could_not_find(self, tmp_path):
        import json
        truth = {"per_image": {"gone.png": {"slots": {}}}}
        truth_path = tmp_path / "slot_gt.json"
        truth_path.write_text(json.dumps(truth))

        report = sampling.build_report(tmp_path, truth_path)

        assert report["missing_images"] == ["gone.png"]