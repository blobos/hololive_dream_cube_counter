import cv2
import numpy as np
import pytest

import experiments.experiment_scripts.panel_detection as panel
import experiments.experiment_scripts.run_counter_experiments as runner


# --- A dialog drawn in code, so these tests need no screenshots -----------
WIDTH, HEIGHT = 860, 560
PANEL = (60, 40, 800, 530)
BACKGROUND = (40, 40, 70)
PANEL_COLOR = (120, 100, 110)
TILE_COLOR = (150, 240, 170)      # pale green tile; too saturated to be a pill
PILL_COLOR = (238, 233, 233)
WARM_GAINS = np.array([127 / 238, 179 / 233, 1.0], dtype=np.float32)

SLOT = 110
TILE = 80
PILL_WIDTH, PILL_HEIGHT = 80, 22
LEFT0 = 110
ROW1_PILL_TOP = 140
ROW_PITCH = 120


def synthetic_dialog(rows=(4, 2), warm=False):
    img = np.full((HEIGHT, WIDTH, 3), BACKGROUND, dtype=np.uint8)
    cv2.rectangle(img, PANEL[:2], PANEL[2:], PANEL_COLOR, -1)

    y = ROW1_PILL_TOP
    for count in rows:
        for column in range(count):
            x = LEFT0 + column * SLOT
            cv2.rectangle(img, (x, y - TILE), (x + TILE - 6, y - 4), TILE_COLOR, -1)
            cv2.rectangle(img, (x, y), (x + PILL_WIDTH, y + PILL_HEIGHT), PILL_COLOR, -1)
        y += ROW_PITCH

    # Oversized currency pill in the footer; a size outlier, not an item pill.
    cv2.rectangle(img, (110, 470), (310, 510), PILL_COLOR, -1)

    if warm:
        img = np.clip(img.astype(np.float32) * WARM_GAINS, 0, 255).astype(np.uint8)
    return img


def test_detect_panel_finds_the_dialog_box():
    box, report = panel.detect_panel(synthetic_dialog())

    assert box == pytest.approx(PANEL, abs=4)
    assert report["area_fraction"] > 0.5
    assert len(report["reference_bgr"]) == 3


def test_neutral_gains_are_identity_for_a_neutral_dialog():
    gains, report = panel.estimate_neutral_gains(synthetic_dialog())

    assert gains == pytest.approx([1.0, 1.0, 1.0], abs=0.03)
    assert report["reference_bgr"] == pytest.approx(list(PILL_COLOR), abs=6)


def test_locate_items_finds_item_pills_and_rows_only():
    analysis = panel.locate_items(synthetic_dialog())

    assert len(analysis["item_pills"]) == 6
    assert [len(row) for row in analysis["rows"]] == [4, 2]
    widths = [box[2] for box in analysis["item_pills"]]
    assert max(widths) <= 1.5 * np.median(widths)   # currency pill excluded


def test_warm_cast_is_recovered_by_white_balance():
    analysis = panel.locate_items(synthetic_dialog(warm=True))

    assert len(analysis["item_pills"]) == 6
    assert [len(row) for row in analysis["rows"]] == [4, 2]


def test_warm_cast_hides_pills_without_white_balance(monkeypatch):
    monkeypatch.setattr(
        panel, "estimate_neutral_gains",
        lambda img: (np.ones(3, np.float32), {}),
    )

    with pytest.raises(ValueError, match="No item quantity pills"):
        panel.locate_items(synthetic_dialog(warm=True))


def test_grid_crop_contains_every_pill_and_stays_inside_the_image():
    analysis = panel.locate_items(synthetic_dialog())
    left, top, right, bottom = analysis["crop_box"]

    assert 0 <= left < right <= WIDTH
    assert 0 <= top < bottom <= HEIGHT
    for x, y, width, height in analysis["item_pills"]:
        assert left <= x and x + width <= right
        assert top <= y and y + height <= bottom
    # tile sits above the first pill row, so the crop must reach above it
    assert top <= ROW1_PILL_TOP - TILE


def test_group_pill_rows_splits_on_vertical_gaps():
    pills = [(0, 0, 10, 5), (20, 2, 10, 5), (0, 100, 10, 5)]

    rows = panel.group_pill_rows(pills, y_tolerance=40)

    assert [len(row) for row in rows] == [2, 1]


def test_select_item_pills_drops_size_outliers():
    item_pills = [(0, 0, 80, 22), (100, 0, 80, 22), (200, 0, 80, 22)]
    currency = (0, 200, 240, 22)          # wide but same height

    kept = panel.select_item_pills([*item_pills, currency])

    assert kept == sorted(item_pills, key=lambda box: (box[1], box[0]))


def test_runner_panel_crop_mode_uses_panel_localization(tmp_path):
    image = synthetic_dialog()
    image_path = tmp_path / "dialog.png"
    assert cv2.imwrite(str(image_path), image)

    assert runner.build_parser().parse_args(
        ["--images", str(tmp_path), "--crop-mode", "panel"]
    ).crop_mode == "panel"

    crop = runner.resolve_crop_box(image_path, "panel", tuple(runner.cc.CROP_BOX))
    assert crop == panel.locate_items(image)["crop_box"]


def test_save_crop_writes_the_item_grid(tmp_path):
    image = synthetic_dialog()
    analysis = panel.locate_items(image)
    out = tmp_path / "crop.png"

    panel.save_crop(image, analysis["crop_box"], out)

    saved = cv2.imread(str(out))
    left, top, right, bottom = analysis["crop_box"]
    assert saved.shape[:2] == (bottom - top, right - left)