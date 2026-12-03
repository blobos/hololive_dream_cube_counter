"""Row-aware counting on a drawn-in-code two-row dialog.

The dialogs are rendered in code so these tests stay fast: they never need the
user's screenshots, and quantities come from an injected recognizer instead of
EasyOCR. Diamonds are convex ("small"); 4-point stars are concave ("big").
"""

from contextlib import nullcontext

import cv2
import numpy as np
import pytest

import cube_counter as cc
import experiments.experiment_scripts.panel_detection as panel
import experiments.experiment_scripts.row_counting as row_counting
import experiments.experiment_scripts.run_counter_experiments as runner


# --- A two-row dialog drawn in code ---------------------------------------
WIDTH, HEIGHT = 1000, 820
PANEL = (60, 40, 940, 780)
BACKGROUND = (40, 40, 70)
PANEL_COLOR = (120, 100, 110)
TILE_COLOR = (150, 240, 170)      # pale tile: too unsaturated to be a gem
PILL_COLOR = (238, 233, 233)
ORB_COLOR = (95, 95, 100)         # unsaturated, so it matches no gem colour

SLOT = 130
LEFT0 = 100
PILL_WIDTH, PILL_HEIGHT = 90, 22
TILE_TOP_ABOVE, TILE_BOTTOM_ABOVE = 105, 25
ROW_TOPS = (150, 365)
GEM_RADIUS = 35

TOP_ROW = ((170, "diamond"), (80, "diamond"), (110, "diamond"),
           (170, "star"), (110, "star"), (80, "star"))
BOTTOM_ROW = ((80, "diamond"), (80, "diamond"), "orb")


def bgr_for_hue(hue, sat=200, val=220):
    hsv = np.uint8([[[hue, sat, val]]])
    return tuple(
        int(channel) for channel in cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)[0, 0]
    )


def _diamond(img, cx, cy, radius, colour):
    points = np.array([[cx, cy - radius], [cx + radius, cy],
                       [cx, cy + radius], [cx - radius, cy]], np.int32)
    cv2.fillPoly(img, [points], colour)


def _star(img, cx, cy, outer, inner, colour):
    radii = [outer, inner] * 4
    points = np.array([[int(cx + r * np.sin(k * np.pi / 4)),
                        int(cy - r * np.cos(k * np.pi / 4))]
                       for k, r in enumerate(radii)], np.int32)
    cv2.fillPoly(img, [points], colour)


def synthetic_dialog(rows=(TOP_ROW, BOTTOM_ROW)):
    """A dialog whose rows are laid out like a wrapped in-game item grid."""
    img = np.full((HEIGHT, WIDTH, 3), BACKGROUND, dtype=np.uint8)
    cv2.rectangle(img, PANEL[:2], PANEL[2:], PANEL_COLOR, -1)

    for row_index, cells in enumerate(rows):
        pill_top = ROW_TOPS[row_index]
        for column, cell in enumerate(cells):
            x = LEFT0 + column * SLOT
            cv2.rectangle(img, (x + 10, pill_top - TILE_TOP_ABOVE),
                          (x + SLOT - 10, pill_top - TILE_BOTTOM_ABOVE),
                          TILE_COLOR, -1)
            cv2.rectangle(img,
                          (x + (SLOT - PILL_WIDTH) // 2, pill_top),
                          (x + (SLOT + PILL_WIDTH) // 2, pill_top + PILL_HEIGHT),
                          PILL_COLOR, -1)
            cx = x + SLOT // 2
            cy = pill_top - (TILE_TOP_ABOVE + TILE_BOTTOM_ABOVE) // 2
            if cell == "orb":
                cv2.circle(img, (cx, cy), 30, ORB_COLOR, -1)
                continue
            hue, shape = cell
            if shape == "diamond":
                _diamond(img, cx, cy, GEM_RADIUS, bgr_for_hue(hue))
            else:
                _star(img, cx, cy, GEM_RADIUS, 12, bgr_for_hue(hue))

    # Oversized currency pill in the footer: a size outlier, not an item pill.
    cv2.rectangle(img, (110, 600), (310, 640), PILL_COLOR, -1)
    return img


def write_dialog(tmp_path, rows=(TOP_ROW, BOTTOM_ROW), name="dialog.png"):
    path = tmp_path / name
    assert cv2.imwrite(str(path), synthetic_dialog(rows))
    return path


def fake_recognizer(text="1000", calls=None):
    def recognize(image):
        assert image.size > 0
        if calls is not None:
            calls.append(image.shape)
        return text
    return recognize


def test_build_row_strips_splits_the_pill_rows():
    image = synthetic_dialog()
    analysis = panel.locate_items(image)

    strips = row_counting.build_row_strips(image, analysis)

    assert [entry["row"] for entry in strips] == [0, 1]
    assert [entry["columns"] for entry in strips] == [list(range(6)), [0, 1, 2]]
    left, _, right, _ = analysis["crop_box"]
    for entry in strips:
        _left, top, _right, bottom = entry["box"]
        assert entry["strip"].shape[:2] == (bottom - top, right - left)
    first, second = strips
    assert first["box"][3] <= second["box"][1]        # strips never overlap
    assert first["strip"].shape[0] == second["strip"].shape[0]


def test_row_aware_sums_the_same_label_across_rows(tmp_path):
    path = write_dialog(tmp_path)

    slots, inventory = row_counting.count_gems_row_aware(
        path, ocr_recognizer=fake_recognizer()
    )

    assert len(slots) == 8
    assert inventory == {
        "red small": 1_000,
        "green small": 3_000,      # one gem in row 0, two in row 1
        "blue small": 1_000,
        "red big": 1_000,
        "blue big": 1_000,
        "green big": 1_000,
    }


def test_row_aware_skips_the_orb_slot(tmp_path, capsys):
    calls = []
    path = write_dialog(tmp_path)

    slots, inventory = row_counting.count_gems_row_aware(
        path, ocr_recognizer=fake_recognizer(calls=calls)
    )

    assert sorted(slots) == [(row, column) for row in (0, 1)
                             for column in range(6 if row == 0 else 2)]
    assert slots[(1, 0)]["row"] == 1
    assert slots[(1, 1)]["slot_index"] == 1
    assert len(calls) == 8               # three bottom-row pills, two gems read
    assert "no confident gem colour" in capsys.readouterr().out
    assert set(inventory) == {"red small", "green small", "blue small",
                              "red big", "blue big", "green big"}


def test_row_aware_still_counts_a_single_row_dialog(tmp_path):
    path = write_dialog(tmp_path, rows=(TOP_ROW,), name="single-row.png")

    slots, inventory = row_counting.count_gems_row_aware(
        path, ocr_recognizer=fake_recognizer()
    )

    assert sorted(slots) == [(0, column) for column in range(6)]
    assert inventory == {
        "red small": 1_000,
        "green small": 1_000,
        "blue small": 1_000,
        "red big": 1_000,
        "blue big": 1_000,
        "green big": 1_000,
    }


def test_runner_accepts_the_row_aware_flag(tmp_path):
    parser = runner.build_parser()
    base = ["--images", str(tmp_path), "--crop-mode", "panel"]

    assert parser.parse_args(base).row_aware is False
    assert parser.parse_args([*base, "--row-aware"]).row_aware is True


def test_runner_routes_row_aware_counting(tmp_path, monkeypatch):
    ground_truth_path = tmp_path / "ground_truth.json"
    ground_truth_path.write_text(
        '{"per_image": {"sample.png": {"red small": 5}}}', encoding="utf-8"
    )
    options = runner.build_parser().parse_args([
        "--images", str(tmp_path),
        "--ground-truth", str(ground_truth_path),
        "--crop-mode", "panel",
        "--row-aware",
    ])
    seen = {}

    def fake_row_aware(image_path, num_slots=cc.NUM_SLOTS, ocr_recognizer=None,
                       ocr_preprocessor=None,
                       min_pct_threshold=cc.MIN_SLOT_PCT):
        seen.update({
            "image_path": image_path,
            "num_slots": num_slots,
            "ocr_recognizer": ocr_recognizer,
            "ocr_preprocessor": ocr_preprocessor,
            "min_pct_threshold": min_pct_threshold,
        })
        return {}, {"red small": 5}

    monkeypatch.setattr(runner.cc, "find_images", lambda _path: ["sample.png"])
    monkeypatch.setattr(runner, "build_recognizer", lambda _options: "recognizer")
    monkeypatch.setattr(runner, "build_preprocessor",
                        lambda _options: "preprocessor")
    monkeypatch.setattr(
        runner, "resolve_crop_box",
        lambda *args: pytest.fail("--row-aware must derive its own crop"),
    )
    monkeypatch.setattr(
        runner, "apply_counter_options", lambda *args, **kwargs: nullcontext(None)
    )
    monkeypatch.setattr(
        runner.cc, "count_gems",
        lambda *args, **kwargs: pytest.fail("default counter must not run"),
    )
    monkeypatch.setattr(runner.row_counting, "count_gems_row_aware",
                        fake_row_aware)

    report = runner.run_experiment(options)

    assert report["results"][0]["prediction"] == {"red small": 5}
    assert report["summary"]["exact_images"] == 1
    assert seen == {
        "image_path": "sample.png",
        "num_slots": cc.NUM_SLOTS,
        "ocr_recognizer": "recognizer",
        "ocr_preprocessor": "preprocessor",
        "min_pct_threshold": cc.MIN_SLOT_PCT,
    }


@pytest.mark.parametrize("extra_args", [
    ["--crop-mode", "fixed"],
    ["--crop-mode", "panel", "--detector", "template"],
    ["--crop-mode", "panel", "--color-normalization", "pill-neutral"],
])
def test_runner_rejects_incompatible_row_aware_options(tmp_path, extra_args):
    with pytest.raises(SystemExit) as excinfo:
        runner.main(["--images", str(tmp_path), "--row-aware", *extra_args])

    assert excinfo.value.code == 2