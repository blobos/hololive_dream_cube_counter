"""Row-aware counting on a drawn-in-code two-row dialog.

The dialogs are rendered in code so these tests stay fast: they never need the
user's screenshots, and quantities come from an injected recognizer instead of
EasyOCR. Diamonds are convex ("small"); 4-point stars are concave ("big").
"""

from contextlib import nullcontext
from types import SimpleNamespace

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
TILE_COLOR = (90, 120, 100)       # muted tile: darker than the pills (so it is
                                  # not the white-balance reference), too
                                  # unsaturated to match a gem colour
PILL_COLOR = (238, 233, 233)
ORB_COLOR = (95, 95, 100)         # unsaturated, so it matches no gem colour

SLOT = 130
LEFT0 = 100
PILL_WIDTH, PILL_HEIGHT = 90, 22
TILE_TOP_ABOVE, TILE_BOTTOM_ABOVE = 105, 25
ROW_TOPS = (150, 365)
ROW_PITCH = ROW_TOPS[1] - ROW_TOPS[0]
GEM_RADIUS = 35

# A crop box with the production proportions: the tile is the top 70% of it and
# the quantity pill sits just below the crop's bottom edge. Used to drive the
# hard-coded (no panel detection) geometry provider.
FIXED_CROP = (LEFT0, ROW_TOPS[0] - TILE_TOP_ABOVE, LEFT0 + 6 * SLOT,
              ROW_TOPS[0] - TILE_TOP_ABOVE + 150)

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


def row_tops(count):
    """Pill tops for ``count`` rows, so the same dialog can wrap 1-3 times."""
    return tuple(ROW_TOPS[0] + index * ROW_PITCH for index in range(count))


def synthetic_dialog(rows=(TOP_ROW, BOTTOM_ROW)):
    """A dialog whose rows are laid out like a wrapped in-game item grid."""
    img = np.full((HEIGHT, WIDTH, 3), BACKGROUND, dtype=np.uint8)
    cv2.rectangle(img, PANEL[:2], PANEL[2:], PANEL_COLOR, -1)

    tops = row_tops(len(rows))
    for row_index, cells in enumerate(rows):
        pill_top = tops[row_index]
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
    footer_top = tops[-1] + ROW_PITCH
    if footer_top + 40 <= PANEL[3]:
        cv2.rectangle(img, (110, footer_top), (310, footer_top + 40),
                      PILL_COLOR, -1)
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


def test_geometry_from_crop_measures_rows_without_the_panel():
    image = synthetic_dialog()

    analysis = row_counting.geometry_from_crop(image, crop_box=FIXED_CROP)

    assert analysis["crop_box"] == FIXED_CROP
    assert [len(row) for row in analysis["rows"]] == [6, 3]
    assert analysis["geometry"]["pitch"] == pytest.approx(float(SLOT))
    assert analysis["geometry"]["source"] == "crop_box"
    assert analysis["geometry"]["columns"] == 6


def test_fixed_geometry_matches_the_production_window_for_a_single_row():
    # One row: the crop box describes the tile, so the gem window is exactly
    # cube_counter.count_gems' crop -> GEM_ZONE_BOTTOM_FRAC region.
    image = synthetic_dialog(rows=(TOP_ROW,))

    analysis = row_counting.geometry_from_crop(image, crop_box=FIXED_CROP)
    strips = row_counting.build_row_strips(image, analysis)

    assert len(analysis["rows"]) == 1
    left, gem_top, right, gem_bottom = strips[0]["gem_box"]
    assert (left, right) == (FIXED_CROP[0], FIXED_CROP[2])
    assert gem_top == FIXED_CROP[1]                    # the crop's top edge
    assert gem_bottom - gem_top == int(0.7 * 150)      # GEM_ZONE_BOTTOM_FRAC
    assert strips[0]["columns"] == list(range(6))


def test_fixed_geometry_anchors_every_row_of_a_wrapped_dialog():
    image = synthetic_dialog()

    analysis = row_counting.geometry_from_crop(image, crop_box=FIXED_CROP)
    strips = row_counting.build_row_strips(image, analysis)

    # A wrapped dialog cannot get its tile height from the crop box, so both
    # rows use the column pitch and stay aligned above their own pills.
    assert analysis["geometry"]["gem_height"] == int(round(0.9 * SLOT))
    assert strips[0]["gem_box"][1] == FIXED_CROP[1]
    assert strips[1]["gem_box"][3] <= ROW_TOPS[1]
    assert strips[0]["gem_box"][3] <= strips[1]["gem_box"][1]


def test_geometry_from_crop_sizes_tiles_from_the_pitch_on_a_multi_row_crop():
    # An already-cropped two-row strip cannot describe one tile height, so the
    # tile has to come from the column pitch instead of the crop height.
    image = synthetic_dialog()
    multi_row_crop = (LEFT0, ROW_TOPS[0] - TILE_TOP_ABOVE,
                      LEFT0 + 6 * SLOT, ROW_TOPS[1] + PILL_HEIGHT + 40)

    analysis = row_counting.geometry_from_crop(image, crop_box=multi_row_crop)
    strips = row_counting.build_row_strips(image, analysis)

    assert [len(row) for row in analysis["rows"]] == [6, 3]
    assert analysis["geometry"]["gem_height"] == int(round(0.9 * SLOT))
    row0 = strips[0]["gem_box"]
    row1 = strips[1]["gem_box"]
    assert row0[3] <= row1[1]                       # gem windows never overlap
    assert row1[3] <= ROW_TOPS[1]                   # row 1's tile ends at its pill
    assert row1[1] <= ROW_TOPS[1] - TILE_TOP_ABOVE + 1  # ...and starts above it


def test_row_aware_fixed_mode_counts_the_same_as_panel_mode(tmp_path):
    path = write_dialog(tmp_path)
    recognizer = fake_recognizer()

    panel_slots, panel_inventory = row_counting.count_gems_row_aware(
        path, ocr_recognizer=recognizer
    )
    fixed_slots, fixed_inventory = row_counting.count_gems_row_aware(
        path, ocr_recognizer=recognizer, crop_mode="fixed", crop_box=FIXED_CROP
    )

    assert fixed_slots.keys() == panel_slots.keys()
    assert fixed_inventory == panel_inventory


def test_row_aware_handles_three_rows(tmp_path):
    rows = (((170, "diamond"),), ((80, "diamond"),), ((80, "star"),))
    path = write_dialog(tmp_path, rows=rows, name="three-rows.png")

    slots, inventory = row_counting.count_gems_row_aware(
        path, ocr_recognizer=fake_recognizer()
    )

    assert sorted(slots) == [(0, 0), (1, 0), (2, 0)]
    assert inventory == {
        "red small": 1_000,
        "green small": 1_000,
        "green big": 1_000,
    }


def test_row_aware_stays_quiet_when_the_orb_is_the_final_tile(tmp_path, capsys):
    path = write_dialog(tmp_path)

    row_counting.count_gems_row_aware(path, ocr_recognizer=fake_recognizer())

    assert "WARNING" not in capsys.readouterr().out


def test_row_aware_warns_when_the_orb_is_not_the_final_tile(tmp_path, capsys):
    rows = (TOP_ROW, ("orb", (80, "diamond")))
    path = write_dialog(tmp_path, rows=rows, name="orb-first.png")

    slots, inventory = row_counting.count_gems_row_aware(
        path, ocr_recognizer=fake_recognizer()
    )

    out = capsys.readouterr().out
    assert "WARNING: row 1 column 0" in out
    assert "green small" in inventory
    assert (1, 0) not in slots


def test_build_row_strips_reports_a_pill_outside_the_grid(capsys):
    # A seventh pill in a six-column grid: it must be reported, not silently
    # dropped, because that is exactly how a gem disappears unnoticed.
    analysis = {
        "crop_box": (100, 45, 880, 195),
        "geometry": {"pitch": float(SLOT), "tile_height": 105},
        "rows": [[(120 + index * SLOT, 150, PILL_WIDTH, PILL_HEIGHT)
                  for index in range(7)]],
    }

    strips = row_counting.build_row_strips(synthetic_dialog(), analysis)

    assert "outside the 6-column grid" in capsys.readouterr().out
    assert strips[0]["columns"] == list(range(6))


def test_runner_accepts_the_row_aware_flag(tmp_path):
    parser = runner.build_parser()
    base = ["--images", str(tmp_path), "--crop-mode", "panel"]

    assert parser.parse_args(base).row_aware is False
    assert parser.parse_args([*base, "--row-aware"]).row_aware is True
    assert parser.parse_args(
        ["--images", str(tmp_path), "--crop-mode", "fixed", "--row-aware"]
    ).row_aware is True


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
                       min_pct_threshold=cc.MIN_SLOT_PCT,
                       crop_mode="panel", crop_box=None):
        seen.update({
            "image_path": image_path,
            "num_slots": num_slots,
            "ocr_recognizer": ocr_recognizer,
            "ocr_preprocessor": ocr_preprocessor,
            "min_pct_threshold": min_pct_threshold,
            "crop_mode": crop_mode,
            "crop_box": crop_box,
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
        "crop_mode": "panel",
        "crop_box": tuple(cc.CROP_BOX),
    }


@pytest.mark.parametrize("extra_args", [
    ["--crop-mode", "scaled"],
    ["--crop-mode", "panel", "--detector", "template"],
    ["--crop-mode", "panel", "--color-normalization", "pill-neutral"],
])
def test_runner_rejects_incompatible_row_aware_options(tmp_path, extra_args):
    with pytest.raises(SystemExit) as excinfo:
        runner.main(["--images", str(tmp_path), "--row-aware", *extra_args])
    assert excinfo.value.code == 2


# --- Production flags: cube_counter.count_gems / run_pipeline / CLI ---------

def test_count_gems_row_aware_routes_to_the_panel_provider(tmp_path):
    path = write_dialog(tmp_path)
    recognizer = fake_recognizer()

    expected_slots, expected_inventory = row_counting.count_gems_row_aware(
        path, ocr_recognizer=recognizer
    )
    slots, inventory = cc.count_gems(
        path, row_aware=True, auto_crop=True, ocr_recognizer=recognizer
    )

    assert slots.keys() == expected_slots.keys()
    assert inventory == expected_inventory


def test_count_gems_row_aware_routes_to_the_fixed_provider(tmp_path):
    path = write_dialog(tmp_path)
    recognizer = fake_recognizer()

    expected_slots, expected_inventory = row_counting.count_gems_row_aware(
        path, ocr_recognizer=recognizer, crop_mode="fixed", crop_box=FIXED_CROP
    )
    slots, inventory = cc.count_gems(
        path, crop_box=FIXED_CROP, row_aware=True, ocr_recognizer=recognizer
    )

    assert slots.keys() == expected_slots.keys()
    assert inventory == expected_inventory


def test_count_gems_auto_crop_uses_the_panel_box(tmp_path, monkeypatch):
    path = write_dialog(tmp_path, rows=(TOP_ROW,), name="single-row.png")
    recognizer = fake_recognizer()
    expected_slots, expected_inventory = cc.count_gems(
        path, crop_box=FIXED_CROP, ocr_recognizer=recognizer
    )

    monkeypatch.setattr(panel, "locate_items",
                        lambda _image: {"crop_box": FIXED_CROP})
    slots, inventory = cc.count_gems(
        path, auto_crop=True, ocr_recognizer=recognizer
    )

    assert slots.keys() == expected_slots.keys()
    assert inventory == expected_inventory


def test_count_gems_pill_neutral_matches_the_experiment_patch(tmp_path):
    path = write_dialog(tmp_path, rows=(TOP_ROW,), name="cast.png")
    image = cv2.imread(str(path))
    cast = np.array([0.82, 1.0, 1.15], dtype=np.float32)
    assert cv2.imwrite(
        str(path), np.clip(image.astype(np.float32) * cast, 0, 255).astype(np.uint8)
    )

    options = SimpleNamespace(
        detector="color",
        allowlist=cc.OCR_ALLOWLIST,
        color_bounds="current",
        occupancy="pill",
        size_method="solidity",
        morphology="current",
        min_slot_pct=cc.MIN_SLOT_PCT,
        area_threshold=400,
        color_normalization="pill-neutral",
    )
    with runner.apply_counter_options(options):
        expected_slots, expected_inventory = cc.count_gems(
            path, crop_box=FIXED_CROP, ocr_recognizer=fake_recognizer()
        )

    slots, inventory = cc.count_gems(
        path,
        crop_box=FIXED_CROP,
        color_normalization="pill-neutral",
        ocr_recognizer=fake_recognizer(),
    )

    assert slots.keys() == expected_slots.keys()
    assert inventory == expected_inventory
    assert inventory == {
        "red small": 1_000,
        "green small": 1_000,
        "blue small": 1_000,
        "red big": 1_000,
        "blue big": 1_000,
        "green big": 1_000,
    }


def test_count_gems_rejects_row_aware_with_pill_neutral(tmp_path):
    path = write_dialog(tmp_path)

    with pytest.raises(ValueError, match="Row-aware"):
        cc.count_gems(
            path, row_aware=True, auto_crop=True,
            color_normalization="pill-neutral",
        )


def test_count_gems_rejects_pill_neutral_for_the_template_detector(
        tmp_path, monkeypatch):
    monkeypatch.setattr(cc, "DETECTOR", "template")

    with pytest.raises(ValueError, match="color detector"):
        cc.count_gems(tmp_path / "missing.png",
                      color_normalization="pill-neutral")


def test_count_gems_rejects_row_aware_for_the_template_detector(
        tmp_path, monkeypatch):
    monkeypatch.setattr(cc, "DETECTOR", "template")

    with pytest.raises(ValueError, match="color detector"):
        cc.count_gems(tmp_path / "missing.png", row_aware=True, auto_crop=True)


def capture_run_pipeline(monkeypatch):
    """Run ``run_pipeline`` without touching the filesystem or the counter."""
    seen = {}
    monkeypatch.setattr(cc, "reset_dir", lambda _path: None)
    monkeypatch.setattr(cc, "expand_archives", lambda _sources, _dest: ["folder"])
    monkeypatch.setattr(cc, "find_images", lambda _folder: ["full.png"])
    monkeypatch.setattr(
        cc, "crop_images", lambda *args, **kwargs: pytest.fail("must not pre-crop")
    )
    monkeypatch.setattr(
        cc, "cumulative_gem_count",
        lambda paths, **kwargs: seen.update(paths=paths, kwargs=kwargs) or ({}, {}),
    )
    return seen


def test_run_pipeline_row_aware_keeps_the_full_image(monkeypatch):
    seen = capture_run_pipeline(monkeypatch)

    cc.run_pipeline(["input"], row_aware=True)

    assert seen["paths"] == ["full.png"]
    assert seen["kwargs"] == {
        "debug": False,
        "row_aware": True,
        "auto_crop": False,
        "color_normalization": "none",
        "crop_box": cc.CROP_BOX,
    }


def test_run_pipeline_row_aware_auto_crop_drops_the_fixed_box(monkeypatch):
    seen = capture_run_pipeline(monkeypatch)

    cc.run_pipeline(["input"], row_aware=True, auto_crop=True)

    assert seen["paths"] == ["full.png"]
    assert "crop_box" not in seen["kwargs"]
    assert seen["kwargs"]["auto_crop"] is True


def test_run_pipeline_row_aware_no_crop_uses_the_strip_as_the_grid(monkeypatch):
    seen = capture_run_pipeline(monkeypatch)

    cc.run_pipeline(["input"], crop=False, row_aware=True)

    assert seen["paths"] == ["full.png"]
    assert "crop_box" not in seen["kwargs"]


def test_main_passes_the_promotion_flags_to_run_pipeline(tmp_path, monkeypatch):
    seen = {}
    monkeypatch.setattr(
        cc, "run_pipeline",
        lambda sources, **kwargs: seen.update(sources=sources, **kwargs) or ({}, {}),
    )
    monkeypatch.setattr(cc, "print_totals", lambda *args, **kwargs: None)

    cc.main([str(tmp_path), "--row-aware", "--auto-crop", "--no-extras"])

    assert seen == {
        "sources": [str(tmp_path)],
        "crop": True,
        "debug": False,
        "row_aware": True,
        "auto_crop": True,
        "color_normalization": "none",
    }


@pytest.mark.parametrize("argv", [
    ["--row-aware", "--color-normalization", "pill-neutral"],
    ["--no-crop", "--auto-crop"],
])
def test_main_rejects_incompatible_promotion_flags(tmp_path, argv):
    with pytest.raises(SystemExit):
        cc.main([str(tmp_path), *argv])


def test_main_rejects_row_aware_for_the_template_detector(tmp_path, monkeypatch):
    monkeypatch.setattr(cc, "DETECTOR", "template")

    with pytest.raises(SystemExit) as excinfo:
        cc.main([str(tmp_path), "--row-aware"])
    assert excinfo.value.code == 2