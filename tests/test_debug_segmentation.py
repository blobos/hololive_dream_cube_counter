"""Focused tests for the segmentation debug visualiser.

These cover the parts that can drift: the per-slot tile geometry, the recorded
pass/fail scoring and sample choice, the call sequence that must match the
matrix adapters, and the stage/manifest output layout. No pretrained model is
downloaded here; inference is monkeypatched.
"""

from pathlib import Path

import json
import numpy as np

import cube_counter as cc
from experiments.experiment_scripts import debug_segmentation as dbg
from experiments.experiment_scripts import segmentation_gems as sg


def test_slot_gem_tile_matches_the_matrix_tile():
    image = np.arange(100 * 600 * 3, dtype=np.uint8).reshape(100, 600, 3)

    tile = sg.slot_gem_tile(image, 2)

    expected = image[:, 200:300][:int(100 * cc.GEM_ZONE_BOTTOM_FRAC)]
    assert np.array_equal(tile, expected)


def _row(image, learned_pixels, agrees):
    return {
        "image": image,
        "learned_pixels": learned_pixels,
        "size_agrees": agrees,
    }


def test_image_scores_missing_mask_and_disagreement_are_failures():
    rows = [
        _row("mixed.png", 900, True),
        _row("mixed.png", 900, False),
        _row("empty.png", 0, False),
    ]

    scores = dbg.image_scores(rows)

    assert scores["mixed.png"] == {
        "compared_slots": 2,
        "produced_masks": 2,
        "agreeing_slots": 1,
        "failed_slots": 1,
        "correct": False,
    }
    assert scores["empty.png"]["produced_masks"] == 0
    assert scores["empty.png"]["correct"] is False


def _score(compared, produced, agreeing, correct):
    return {
        "compared_slots": compared,
        "produced_masks": produced,
        "agreeing_slots": agreeing,
        "failed_slots": compared - agreeing,
        "correct": correct,
    }


def test_select_samples_prefers_a_failure_and_a_correct_sample():
    scores = {
        "failure_a.png": _score(3, 1, 0, False),
        "failure_b.png": _score(2, 1, 1, False),
        "correct_a.png": _score(2, 2, 2, True),
        "correct_b.png": _score(4, 4, 4, True),
    }

    chosen = dbg.select_samples(scores)

    assert [sample["category"] for sample in chosen] == ["failure", "correct"]
    assert chosen[0]["image"] == "failure_a.png"
    assert chosen[1]["image"] == "correct_b.png"


def test_select_samples_falls_back_to_worst_and_closest_failures():
    scores = {
        "worst.png": _score(3, 1, 0, False),
        "middle.png": _score(2, 1, 1, False),
        "closest.png": _score(4, 4, 3, False),
    }

    chosen = dbg.select_samples(scores)

    assert [sample["image"] for sample in chosen] == ["worst.png", "closest.png"]
    assert all(sample["category"] == "failure" for sample in chosen)


def test_select_samples_falls_back_to_two_correct_samples():
    scores = {
        "first.png": _score(2, 2, 2, True),
        "second.png": _score(3, 3, 3, True),
    }

    chosen = dbg.select_samples(scores)

    assert [sample["image"] for sample in chosen] == ["second.png", "first.png"]
    assert all(sample["category"] == "correct" for sample in chosen)


def test_select_samples_does_not_duplicate_a_single_candidate():
    chosen = dbg.select_samples({"only.png": _score(1, 0, 0, False)})

    assert [sample["image"] for sample in chosen] == ["only.png"]


def test_failure_samples_returns_every_failure_worst_first():
    scores = {
        "worst.png": _score(3, 1, 0, False),
        "middle.png": _score(2, 1, 1, False),
        "closest.png": _score(4, 4, 3, False),
        "correct.png": _score(4, 4, 4, True),
    }

    chosen = dbg.failure_samples(scores)

    assert [sample["image"] for sample in chosen] == [
        "worst.png", "middle.png", "closest.png",
    ]
    assert all(sample["category"] == "failure" for sample in chosen)


def _fake_item(row=None):
    return {
        "image": "strip.png",
        "row": row,
        "pixels": np.full((100, 600, 3), 60, dtype=np.uint8),
    }


def test_analyse_entry_reuses_the_matrix_foreground_adapter(monkeypatch):
    mask = np.zeros((70, 100), dtype=np.uint8)
    mask[10:40, 10:40] = 255
    seen = {}

    def fake_foreground(tile, name, device="cpu", threshold=0.5):
        seen.update(shape=tile.shape, model=name, threshold=threshold)
        return mask.copy(), 0.0123

    monkeypatch.setattr(sg, "foreground_mask", fake_foreground)
    monkeypatch.setattr(dbg.cc, "find_occupied_slots", lambda _img, **_kw: [0])
    monkeypatch.setattr(
        dbg.matrix, "hsv_gem_mask_for_slot",
        lambda _zone, _slot: ("green", mask.copy()),
    )

    analyses = dbg.analyse_entry("fcn_resnet50", _fake_item(), threshold=0.5)

    assert seen == {
        "shape": (70, 100, 3),
        "model": "fcn_resnet50",
        "threshold": 0.5,
    }
    slot = analyses[0]
    assert slot["raw_mask"].shape == (70, 100)
    assert slot["learned_pixels"] == 900
    assert slot["hsv_pixels"] == 900
    assert slot["learned_size"] == "small"
    assert slot["agrees"] is True
    assert slot["status"] == "ok"
    assert all(entry["status"] == "empty" for entry in analyses[1:])


def test_analyse_entry_skips_slots_without_an_hsv_mask(monkeypatch):
    called = {"foreground": False}

    def fake_foreground(*_args, **_kwargs):
        called["foreground"] = True
        return np.zeros((70, 100), np.uint8), 0.0

    monkeypatch.setattr(sg, "foreground_mask", fake_foreground)
    monkeypatch.setattr(dbg.cc, "find_occupied_slots", lambda _img, **_kw: [0])
    monkeypatch.setattr(
        dbg.matrix, "hsv_gem_mask_for_slot",
        lambda _zone, _slot: ("green", np.zeros((70, 100), np.uint8)),
    )

    analyses = dbg.analyse_entry("fcn_resnet50", _fake_item())

    assert called["foreground"] is False
    assert analyses[0]["status"].startswith("skipped")
    assert analyses[0]["learned_pixels"] is None


def _fake_analyses():
    mask = np.zeros((70, 100), dtype=np.uint8)
    mask[10:40, 10:40] = 255
    entries = [{
        "slot": 0,
        "occupied": True,
        "status": "ok",
        "colour": "green",
        "hsv_mask": mask.copy(),
        "hsv_pixels": 900,
        "hsv_size": "small",
        "hsv_solidity": 1.0,
        "raw_mask": mask.copy(),
        "post_mask": mask.copy(),
        "learned_pixels": 900,
        "learned_size": "small",
        "learned_solidity": 1.0,
        "agrees": True,
        "seconds": 0.01,
    }]
    entries += [
        {"slot": slot, "occupied": False, "status": "empty"}
        for slot in range(1, cc.NUM_SLOTS)
    ]
    return entries


def test_write_sample_writes_every_stage_and_contact_sheet(tmp_path, monkeypatch):
    monkeypatch.setattr(dbg, "analyse_entry", lambda *_a, **_k: _fake_analyses())
    out = tmp_path / "shot"

    record = dbg.write_sample("fcn_resnet50", "shot.png", [_fake_item()], out)

    assert sorted(path.name for path in out.iterdir()) == sorted(
        dbg.STAGE_FILENAMES
    )
    assert (out / "08_contact_sheet.png").stat().st_size > 0
    assert Path(record["output_dir"]).name == "shot"
    assert record["rows"] == [{"row": None, "output_dir": record["output_dir"]}]


def test_write_sample_uses_row_subfolders_for_row_aware_pipelines(
        tmp_path, monkeypatch):
    monkeypatch.setattr(dbg, "analyse_entry", lambda *_a, **_k: _fake_analyses())
    out = tmp_path / "wrapped"
    entries = [_fake_item(row=0), _fake_item(row=1)]

    record = dbg.write_sample(
        "deeplabv3_mobilenet_v3_large", "wrapped.png", entries, out
    )

    assert [row["row"] for row in record["rows"]] == [0, 1]
    for row in (0, 1):
        row_dir = out / f"row{row}"
        assert sorted(path.name for path in row_dir.iterdir()) == sorted(
            dbg.STAGE_FILENAMES
        )
    assert (out / "contact_sheet.png").stat().st_size > 0
    assert [Path(row["output_dir"]).name for row in record["rows"]] == [
        "row0", "row1",
    ]


def test_stage_regions_handles_an_empty_final_mask():
    analyses = [
        {"slot": slot, "occupied": False, "status": "empty"}
        for slot in range(cc.NUM_SLOTS)
    ]

    panel = dbg._stage_regions(_fake_item(), analyses)

    assert panel.size == (420, 49)


def test_build_manifest_records_selected_samples_and_processing(
        tmp_path, monkeypatch):
    report = {
        "images_dir": str(tmp_path / "images"),
        "input_processing": {
            "crop_mode": "none",
            "row_aware": False,
            "color_normalization": "none",
            "crop_box": None,
            "reference_size": [1920, 1080],
        },
        "threshold": 0.5,
        "models": {
            "production_hsv": {
                "rows": [_row("a.png", 10, True), _row("b.png", 10, True)],
            },
            "fcn_resnet50": {
                "rows": [_row("a.png", 0, False), _row("b.png", 0, False)],
            },
        },
    }
    (tmp_path / "report.json").write_text(
        json.dumps(report), encoding="utf-8"
    )

    def fake_prepare(paths, **_kwargs):
        return ([{
            "image": Path(path).name,
            "row": None,
            "pixels": np.zeros((10, 60, 3), dtype=np.uint8),
        } for path in paths], [])

    def fake_write(model, image, entries, out_dir, threshold=0.5):
        return {
            "image": image,
            "output_dir": str(out_dir),
            "rows": [{"row": None, "output_dir": str(out_dir)}],
        }

    monkeypatch.setattr(dbg.matrix, "prepare_images", fake_prepare)
    monkeypatch.setattr(dbg, "write_sample", fake_write)

    manifest = dbg.build_manifest(
        reports_dir=tmp_path,
        output_dir=tmp_path / "out",
        cohort_files=(("fixture", "report.json"),),
    )

    assert (tmp_path / "out" / dbg.MANIFEST_NAME).exists()
    assert manifest["selection_policy"] == dbg.SELECTION_POLICY
    assert manifest["cohorts"][0]["name"] == "fixture"
    assert manifest["cohorts"][0]["input_processing"]["crop_mode"] == "none"
    assert "images" not in manifest["cohorts"][0]["input_processing"]

    outputs = {entry["model"]: entry for entry in manifest["outputs"]}
    assert outputs["production_hsv"]["correct_sample_available"] is True
    assert outputs["production_hsv"]["image_counts"] == {
        "total": 2, "failure": 0, "correct": 2,
    }
    assert outputs["production_hsv"]["failure_images"] == []
    assert outputs["production_hsv"]["correct_images"] == ["a.png", "b.png"]
    assert [sample["category"] for sample in
            outputs["production_hsv"]["samples"]] == ["correct", "correct"]
    assert outputs["fcn_resnet50"]["correct_sample_available"] is False
    assert outputs["fcn_resnet50"]["image_counts"] == {
        "total": 2, "failure": 2, "correct": 0,
    }
    assert outputs["fcn_resnet50"]["failure_images"] == ["a.png", "b.png"]
    assert [sample["category"] for sample in
            outputs["fcn_resnet50"]["samples"]] == ["failure", "failure"]

    failures_path = tmp_path / "out" / dbg.FAILURES_NAME
    assert failures_path.exists()
    failure_text = failures_path.read_text(encoding="utf-8")
    assert "`fcn_resnet50` / fixture" in failure_text
    assert "2 of 2 images fail; 0 correct." in failure_text
    assert "0 of 2 images fail; 2 correct." in failure_text

    for output in manifest["outputs"]:
        category_dir = ("fail" if output["model"] == "fcn_resnet50"
                        else "correct")
        for sample in output["samples"]:
            parts = Path(sample["output_dir"]).parts
            assert output["model"] in parts
            assert output["cohort"] in parts
            assert category_dir in parts
            assert Path(sample["output_dir"]).name == Path(
                sample["image"]
            ).stem

    all_failures_manifest = dbg.build_manifest(
        reports_dir=tmp_path,
        output_dir=tmp_path / "out",
        cohort_files=(("fixture", "report.json"),),
        all_failures=True,
    )
    all_outputs = {
        entry["model"]: entry for entry in all_failures_manifest["outputs"]
    }
    assert (all_failures_manifest["selection_policy"]
            == dbg.ALL_FAILURES_POLICY)
    assert len(all_outputs["fcn_resnet50"]["samples"]) == 2
    assert all_outputs["production_hsv"]["samples"] == []