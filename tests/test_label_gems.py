"""The typing rules and the answer-key export of label_gems.py."""

import json

import cv2
import numpy as np
import pytest

import experiments.experiment_scripts.panel_detection as panel

lg = pytest.importorskip("label_gems")


@pytest.mark.parametrize("raw, expected", [
    ("", 0),
    ("4100", 4_100),
    ("4.1K", 4_100),
    ("1,800", 1_800),
    ("1.2k", 1_200),
    ("4 K", 4_000),
    ("325", 325),
    ("0", 0),
    ("12x", None),
    (".5", None),
    ("abc", None),
])
def test_parse_value(raw, expected):
    assert lg.parse_value(raw) == expected


def test_natural_sort_puts_2_before_10():
    names = ["Screenshot (10).png", "Screenshot (2).png", "a.png"]
    assert sorted(names, key=lg.natural_key) == ["a.png", "Screenshot (2).png",
                                                 "Screenshot (10).png"]


def state_with(images):
    return {"version": 1, "images": images}


def test_export_separates_reviewed_flagged_skipped_unreviewed(tmp_path, capsys):
    state = state_with({
        "a.png": {"values": {"red small": 4_100}, "reviewed": True},
        "b.png": {"values": {"red small": 100, "blue big": 7}, "reviewed": True,
                  "flag": True},
        "c.png": {"skipped": True},
        "d.png": {"values": {}, "reviewed": False},
    })
    out = tmp_path / "ground_truth.json"
    payload = lg.export_labels(state, out)
    written = json.loads(out.read_text())

    assert written == payload
    assert written["source_images"] == 2
    assert written["per_image"] == {"a.png": {"red small": 4_100},
                                    "b.png": {"red small": 100, "blue big": 7}}
    assert written["totals"] == {"red small": 4_200, "blue big": 7}
    assert list(written["totals"]) == ["red small", "blue big"]   # LABEL_ORDER
    assert written["flagged"] == ["b.png"]
    assert written["skipped"] == ["c.png"]
    assert written["unreviewed"] == ["d.png"]
    assert "Verified totals:" in capsys.readouterr().out


def test_export_points_at_values_the_pipeline_got_wrong(tmp_path, capsys):
    state = state_with({"a.png": {"values": {"red small": 4_100}, "reviewed": True}})
    prefill = {"images": {"a.png": {"red small": 4_000, "blue big": 7}}}
    lg.export_labels(state, tmp_path / "ground_truth.json", prefill=prefill)

    printed = capsys.readouterr().out
    assert "pipeline" in printed
    assert "4,000" in printed and "4,100" in printed
    assert "6/8 values agree" in printed      # the two differing values above


# --- Row-aware thumbnails for a wrapped dialog ----------------------------
# A minimal two-row dialog drawn in code, laid out like the labeler's panel
# crops: six tiles on row 0, two gems plus the orb on row 1.

_LBL_W, _LBL_H = 1000, 820
_LBL_SLOT = 130
_LBL_LEFT = 100
_LBL_ROW_TOPS = (150, 365)
_LBL_TOP_ROW = ((170, "diamond"), (80, "diamond"), (110, "diamond"),
                (170, "star"), (110, "star"), (80, "star"))
_LBL_BOTTOM_ROW = ((80, "diamond"), (80, "diamond"), "orb")


def _hue_bgr(hue, sat=200, val=220):
    hsv = np.uint8([[[hue, sat, val]]])
    return tuple(int(channel) for channel in cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)[0, 0])


def _fill_diamond(img, cx, cy, radius, colour):
    points = np.array([[cx, cy - radius], [cx + radius, cy],
                       [cx, cy + radius], [cx - radius, cy]], np.int32)
    cv2.fillPoly(img, [points], colour)


def _fill_star(img, cx, cy, outer, inner, colour):
    radii = [outer, inner] * 4
    points = np.array([[int(cx + r * np.sin(k * np.pi / 4)),
                        int(cy - r * np.cos(k * np.pi / 4))]
                       for k, r in enumerate(radii)], np.int32)
    cv2.fillPoly(img, [points], colour)


def _two_row_dialog(rows=(_LBL_TOP_ROW, _LBL_BOTTOM_ROW)):
    img = np.full((_LBL_H, _LBL_W, 3), (40, 40, 70), dtype=np.uint8)
    cv2.rectangle(img, (60, 40), (940, 780), (120, 100, 110), -1)
    for row_index, cells in enumerate(rows):
        pill_top = _LBL_ROW_TOPS[row_index]
        for column, cell in enumerate(cells):
            x = _LBL_LEFT + column * _LBL_SLOT
            cv2.rectangle(img, (x + 10, pill_top - 105),
                          (x + _LBL_SLOT - 10, pill_top - 25), (90, 120, 100), -1)
            cv2.rectangle(img, (x + 20, pill_top), (x + 110, pill_top + 22),
                          (238, 233, 233), -1)
            cx, cy = x + _LBL_SLOT // 2, pill_top - 65
            if cell == "orb":
                cv2.circle(img, (cx, cy), 30, (95, 95, 100), -1)
                continue
            hue, shape = cell
            colour = _hue_bgr(hue)
            if shape == "diamond":
                _fill_diamond(img, cx, cy, 35, colour)
            else:
                _fill_star(img, cx, cy, 35, 12, colour)
    return img


def _grid_crop(image):
    """The same item-grid crop `panel_detection --save-crops` gives the labeler."""
    left, top, right, bottom = panel.locate_items(image)["crop_box"]
    return image[top:bottom, left:right]


def _production_crop(image):
    """A CROP_BOX-proportioned single row: pills sit in the 73-89% band."""
    return image[45:195, _LBL_LEFT:_LBL_LEFT + 6 * _LBL_SLOT]


def test_analyse_uses_row_aware_thumbnails_for_a_two_row_dialog():
    detection = lg.analyse(_grid_crop(_two_row_dialog()))

    assert detection["row_aware"] is True
    assert detection["orb"] == (1, 2)                 # orb is the final tile
    assert sorted(detection["slots"]) == (
        [(0, column) for column in range(6)] + [(1, 0), (1, 1)]
    )

    for key, info in detection["slots"].items():
        left, top, right, bottom = info["thumb_box"]
        assert 0 <= left < right <= _LBL_W
        assert 0 <= top < bottom <= _LBL_H
        assert (info["row"], info["column"]) == key

    top_box = detection["slots"][(0, 0)]["thumb_box"]
    bottom_box = detection["slots"][(1, 0)]["thumb_box"]
    assert bottom_box[1] > top_box[1]                 # row 1 sits below row 0


def test_analyse_keeps_single_row_slots_as_integers():
    detection = lg.analyse(_production_crop(_two_row_dialog()))

    assert detection["row_aware"] is False
    assert detection["orb"] is None
    assert all(isinstance(key, int) for key in detection["slots"])
    assert sorted(detection["slots"]) == list(range(6))


def test_slot_key_is_json_safe():
    assert lg._slot_key(3) == "3"
    assert lg._slot_key((1, 2)) == "1:2"
