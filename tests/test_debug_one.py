import numpy as np
from PIL import Image

import debug_one


def test_scan_image_can_show_pill_neutral_clipping(monkeypatch):
    original = np.full((225, 1194, 3), 100, dtype=np.uint8)
    original[0, 0] = 140
    corrected = np.full_like(original, 150)
    report = {"gains": [2.0, 1.0, 1.0], "clipped_pixel_pct": 0.1}

    monkeypatch.setattr(debug_one, "load_strip", lambda _path, _crop: original)
    monkeypatch.setattr(
        debug_one, "normalize_from_pill_band", lambda _strip: (corrected, report)
    )
    monkeypatch.setattr(debug_one.cc, "find_occupied_slots", lambda _strip: [])
    monkeypatch.setattr(debug_one.cc, "apply_color_thresholds", lambda _zone: {})
    monkeypatch.setattr(debug_one.cc, "detect_gems_by_grid", lambda _masks, _indices: {})
    monkeypatch.setattr(debug_one, "pill_percentages", lambda _strip: [])

    scan = debug_one.scan_image("image.png", color_normalization="pill-neutral")

    assert np.array_equal(scan["strip"], corrected)
    assert scan["normalization_report"] == report
    assert scan["clipped_mask"][0, 0]
    assert not scan["clipped_mask"][0, 1]


def test_normalization_stage_highlights_clipped_pixels():
    original = np.zeros((10, 10, 3), dtype=np.uint8)
    scan = {
        "original_strip": original,
        "strip": original.copy(),
        "clipped_mask": np.eye(10, dtype=bool),
        "normalization_report": {
            "reference_bgr": [127.0, 179.0, 233.0],
            "gains": [1.0, 1.0, 1.0],
            "clipped_pixel_pct": 10.0,
        },
    }

    stage = debug_one.stage_normalization(scan)

    clipped_pixel = stage.getpixel((10 + 8, 24))
    clear_pixel = stage.getpixel((10 + 8 + 1, 24))
    assert clipped_pixel[0] > clipped_pixel[1]
    assert clipped_pixel[0] > clipped_pixel[2]
    assert clear_pixel == (0, 0, 0)


def test_print_table_reports_ambiguous_occupied_slots_without_orb_assumption(capsys):
    scan = {
        "slots": {},
        "pill_pcts": [80, 0, 0, 0, 0, 0],
        "occupied": [0],
        "gem_indices": [0],
    }

    debug_one.print_table(scan, {})

    output = capsys.readouterr().out
    assert "occupied, no confident colour" in output
    assert "orb" not in output


def test_grid_handles_two_panels_and_a_single_panel():
    first = Image.new("RGB", (30, 10), (255, 0, 0))
    second = Image.new("RGB", (20, 10), (0, 255, 0))

    two = debug_one.grid([first, second], cols=2)
    single = debug_one.grid([first], cols=2)

    assert two.size == (30 + 8 + 20, 10)
    assert single.size == (30, 10)


def test_scan_strip_uses_the_columns_it_is_given(monkeypatch):
    strip = np.full((140, 780, 3), 60, dtype=np.uint8)
    used = {}

    def fail_find_occupied_slots(_strip):
        raise AssertionError("row-aware mode must supply the columns")

    def record_indices(_masks, indices):
        used["indices"] = list(indices)
        return {}

    monkeypatch.setattr(debug_one.cc, "find_occupied_slots",
                        fail_find_occupied_slots)
    monkeypatch.setattr(debug_one.cc, "apply_color_thresholds", lambda _zone: {})
    monkeypatch.setattr(debug_one.cc, "detect_gems_by_grid", record_indices)

    scan = debug_one.scan_strip(strip, columns=[0, 2])

    assert scan["occupied"] == [0, 2]
    assert used["indices"] == [0, 2]
    assert scan["slots"] == {}


def test_debug_row_aware_image_writes_one_folder_per_row(tmp_path, monkeypatch):
    strip = np.full((140, 780, 3), 60, dtype=np.uint8)
    masks = {name: np.zeros((98, 780), np.uint8)
             for name in ("blue", "green", "yellow", "red")}

    def row_entry(row, columns):
        return {"row": row, "box": (0, 0, 780, 140), "strip": strip,
                "columns": columns, "pills": []}

    def fake_scan_strip(strip_bgr, color_normalization="none", columns=None):
        return {"strip": strip_bgr, "occupied": list(columns or []),
                "gem_indices": list(columns or []), "masks": masks, "slots": {},
                "pill_pcts": [0.0] * 6}

    monkeypatch.setattr(
        debug_one, "load_row_strips",
        lambda _path: ({"panel": (0, 0, 1, 1)},
                       [row_entry(0, [0, 1, 2]), row_entry(1, [0])]),
    )
    monkeypatch.setattr(debug_one, "scan_strip", fake_scan_strip)

    report = debug_one.debug_row_aware_image("dialog.png", tmp_path,
                                             run_ocr=False)

    assert [row["entry"]["row"] for row in report["rows"]] == [0, 1]
    assert report["out"] == tmp_path / "dialog"
    for row in report["rows"]:
        assert (row["out"] / "01_strip.png").exists()
        assert (row["out"] / "07_contact_sheet.png").exists()
