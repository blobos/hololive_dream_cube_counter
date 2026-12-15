import json
from contextlib import nullcontext
from pathlib import Path

import pytest

from experiments.experiment_scripts import ocr_engine_matrix as matrix
from experiments.experiment_scripts import run_counter_experiments as runner


def _fake_report(engine, preprocess, exact=2, images=2, elapsed=1.5,
                 cpu_seconds=0.75, mismatched=0, absolute=0, slots=3,
                 text_exact=2):
    return {
        "options": {
            "engine": engine,
            "preprocess": preprocess,
            "crop_mode": "none",
            "row_aware": False,
            "color_normalization": "none",
            "images": "imgs",
            "ground_truth": "gt.json",
            "limit": 0,
        },
        "summary": {
            "images": images,
            "exact_images": exact,
            "image_accuracy_pct": round(100 * exact / images, 1),
            "mismatched_labels": mismatched,
            "absolute_error": absolute,
            "elapsed_seconds": elapsed,
            "cpu_seconds": cpu_seconds,
            "average_cpu_utilization_pct": round(
                cpu_seconds / elapsed * 100, 1
            ),
            "scored_slots": slots,
            "text_exact": text_exact,
            "text_accuracy_pct": round(100 * text_exact / slots, 2),
            "quantity_exact": text_exact,
            "quantity_accuracy_pct": round(100 * text_exact / slots, 2),
            "parse_ok": slots,
            "mean_confidence": 0.9,
            "unscored": {"missed_by_detection": 0, "unexpected_slots": 0},
        },
        "failures": [],
        "results": [],
    }


def _config(tmp_path, engines=("onnxtr",), preprocess=("tight",), limit=0):
    return matrix.MatrixConfig(
        engines=engines,
        preprocess_modes=preprocess,
        images=Path("imgs"),
        gem_ground_truth=Path("gt.json"),
        slot_ground_truth=Path("slot_gt.json"),
        output_dir=tmp_path,
        limit=limit,
    )


def test_execution_metrics_reports_wall_cpu_and_core_utilization(monkeypatch):
    monkeypatch.setattr(runner.time, "perf_counter", lambda: 12.0)
    monkeypatch.setattr(runner.time, "process_time", lambda: 23.0)

    metrics = runner.execution_metrics(started_wall=10.0, started_cpu=22.0)

    assert metrics == {
        "elapsed_seconds": 2.0,
        "cpu_seconds": 1.0,
        "average_cpu_utilization_pct": 50.0,
    }


def test_cell_filename_and_id_are_stable():
    assert matrix.cell_filename("onnxtr", "tight", "none") == \
        "matrix-onnxtr-tight-none.json"
    assert matrix.cell_filename("onnxtr", "tight", "none", "ocr-only") == \
        "ocr-only-onnxtr-tight-none.json"
    assert matrix.cell_filename(
        "onnxtr", "tight", "none", color_normalization="pill-neutral"
    ) == "matrix-onnxtr-tight-none-pill-neutral.json"


def test_cells_match_compares_only_recorded_keys():
    desired = {"engine": "onnxtr", "preprocess": "tight", "crop_mode": "none",
               "row_aware": False, "color_normalization": "none",
               "images": "imgs", "ground_truth": "gt.json", "limit": 0}
    existing = {**desired, "output": "/tmp/x.json", "verbose": False,
                "crop_box": [1, 2, 3, 4]}

    assert matrix.cells_match(existing, desired, matrix.COMPARE_KEYS)
    assert not matrix.cells_match(
        {**existing, "preprocess": "current"}, desired, matrix.COMPARE_KEYS
    )
    assert not matrix.cells_match(
        {k: v for k, v in existing.items() if k != "limit"},
        desired, matrix.COMPARE_KEYS,
    )


def test_run_cell_resumes_a_matching_cell_without_recompute(tmp_path, monkeypatch):
    config = _config(tmp_path)
    output = tmp_path / "inventory" / matrix.cell_filename("onnxtr", "tight")
    output.parent.mkdir(parents=True)
    saved = _fake_report("onnxtr", "tight")
    saved["options"]["images"] = str(config.images)
    saved["options"]["ground_truth"] = str(config.gem_ground_truth)
    output.write_text(json.dumps(saved), encoding="utf-8")

    def boom(*_args, **_kwargs):
        raise AssertionError("a matching cell must not be recomputed")

    monkeypatch.setattr(matrix.runner, "run_experiment", boom)

    report, status = matrix.run_cell(config, "onnxtr", "tight")

    assert status == "resumed"
    assert report["summary"]["exact_images"] == 2
    assert report["cell"]["mode"] == "matrix"


def test_run_cell_recomputes_when_options_differ(tmp_path, monkeypatch):
    config = _config(tmp_path)
    output = tmp_path / "inventory" / matrix.cell_filename("onnxtr", "tight")
    output.parent.mkdir(parents=True)
    stale = _fake_report("onnxtr", "current")  # different preprocess
    stale["options"]["images"] = str(config.images)
    stale["options"]["ground_truth"] = str(config.gem_ground_truth)
    output.write_text(json.dumps(stale), encoding="utf-8")

    calls = []

    def fake_run(options):
        calls.append(options.preprocess)
        return _fake_report("onnxtr", options.preprocess)

    monkeypatch.setattr(matrix.runner, "run_experiment", fake_run)

    report, status = matrix.run_cell(config, "onnxtr", "tight")

    assert status == "run"
    assert calls == ["tight"]
    assert json.loads(output.read_text(encoding="utf-8"))["cell"]["preprocess"] == "tight"


def test_run_cell_force_recomputes_even_when_options_match(tmp_path, monkeypatch):
    config = _config(tmp_path)
    output = tmp_path / "inventory" / matrix.cell_filename("onnxtr", "tight")
    output.parent.mkdir(parents=True)
    saved = _fake_report("onnxtr", "tight")
    saved["options"]["images"] = str(config.images)
    saved["options"]["ground_truth"] = str(config.gem_ground_truth)
    output.write_text(json.dumps(saved), encoding="utf-8")

    monkeypatch.setattr(
        matrix.runner, "run_experiment",
        lambda options: _fake_report("onnxtr", options.preprocess),
    )

    _report, status = matrix.run_cell(config, "onnxtr", "tight", force=True)

    assert status == "run"


def test_run_cell_corrupt_json_is_recomputed(tmp_path, monkeypatch):
    config = _config(tmp_path)
    output = tmp_path / "inventory" / matrix.cell_filename("onnxtr", "tight")
    output.parent.mkdir(parents=True)
    output.write_text("{not json", encoding="utf-8")

    monkeypatch.setattr(
        matrix.runner, "run_experiment",
        lambda options: _fake_report("onnxtr", options.preprocess),
    )

    _report, status = matrix.run_cell(config, "onnxtr", "tight")

    assert status == "run"


def test_run_matrix_skips_unavailable_engines_with_a_reason(tmp_path, monkeypatch):
    config = _config(tmp_path, engines=("tesseract", "onnxtr"))
    monkeypatch.setattr(
        matrix, "engine_available",
        lambda engine: (engine != "tesseract",
                        "the Tesseract executable is not on PATH"),
    )
    monkeypatch.setattr(
        matrix.runner, "run_experiment",
        lambda options: _fake_report(options.engine, options.preprocess),
    )
    monkeypatch.setattr(
        matrix.runner, "run_ocr_only",
        lambda options: _fake_report(options.engine, options.preprocess),
    )

    cells, skipped, ocr_cells = matrix.run_matrix(config, log=lambda *_a: None)

    assert [cell["cell"]["engine"] for cell in cells] == ["onnxtr"]
    assert skipped == [{
        "engine": "tesseract",
        "reason": "the Tesseract executable is not on PATH",
    }]
    # OCR-only cells are skipped for an unavailable engine too.
    assert all(cell["cell"]["engine"] != "tesseract" for cell in ocr_cells)


def test_run_matrix_records_ocr_only_cells(tmp_path, monkeypatch):
    config = _config(tmp_path, engines=("onnxtr",), preprocess=("tight", "current"))
    monkeypatch.setattr(matrix, "engine_available", lambda _engine: (True, ""))
    monkeypatch.setattr(
        matrix.runner, "run_experiment",
        lambda options: _fake_report(options.engine, options.preprocess),
    )
    monkeypatch.setattr(
        matrix.runner, "run_ocr_only",
        lambda options: _fake_report(options.engine, options.preprocess),
    )

    cells, _skipped, ocr_cells = matrix.run_matrix(config, log=lambda *_a: None)

    assert len(cells) == 2
    assert [cell["cell"]["mode"] for cell in ocr_cells] == ["ocr-only", "ocr-only"]
    assert [cell["cell"]["preprocess"] for cell in ocr_cells] == ["tight", "current"]


def test_build_index_and_render_markdown(tmp_path, monkeypatch):
    config = _config(tmp_path, engines=("onnxtr",), preprocess=("tight",))
    inventory_cell = {
        "status": "run",
        "cell": {"id": "matrix-onnxtr-tight-none", "engine": "onnxtr",
                 "preprocess": "tight", "crop_mode": "none", "mode": "matrix"},
        **_fake_report("onnxtr", "tight"),
    }
    inventory_cell["results"] = [{
        "image": "a.png",
        "score": {"mismatches": {
            "yellow small": {"prediction": 0, "ground_truth": 1000}
        }},
    }]
    ocr_cell = {
        "status": "run",
        "cell": {"id": "ocr-only-onnxtr-tight-none", "engine": "onnxtr",
                 "preprocess": "tight", "crop_mode": "none", "mode": "ocr-only"},
        **_fake_report("onnxtr", "tight"),
        "failures": [{
            "image": "a.png", "slot": "1", "label": "yellow small",
            "expected_text": "1K", "expected_quantity": 1000,
            "raw_text": "CK", "parsed": 0, "confidence": 0.5,
        }],
    }

    index = matrix.build_index([inventory_cell], [], [ocr_cell], config,
                               cuda_available=False)
    markdown = matrix.render_markdown(index)

    assert index["hardware"]["cpu_only"] is True
    assert "CPU only" in markdown
    assert "| `onnxtr` | `tight` | 2/2 |" in markdown
    assert "CK" in markdown and "1K" in markdown
    assert "yellow small: 0 vs 1000" in markdown
    assert "## OCR-level slot accuracy" in markdown
    assert index["baseline_cells"] == {}
    assert "Slot ground truth: `slot_gt.json`" in markdown


def test_build_index_includes_cpu_metrics_and_engine_aggregates(tmp_path):
    config = _config(tmp_path, engines=("onnxtr",),
                     preprocess=("current", "tight"), limit=2)
    cells = []
    for preprocess, elapsed, cpu_seconds in (
            ("current", 2.0, 1.0), ("tight", 4.0, 3.0)):
        cells.append({
            "status": "run",
            "cell": {"engine": "onnxtr", "preprocess": preprocess,
                     "crop_mode": "none", "mode": "matrix"},
            **_fake_report("onnxtr", preprocess, elapsed=elapsed,
                           cpu_seconds=cpu_seconds),
        })
        cells[-1]["results"] = [
            {"image": "a.png", "score": {"mismatches": {}}},
            {"image": "b.png", "score": {"mismatches": {}}},
        ]

    index = matrix.build_index(cells, [], [], config, cuda_available=False)
    markdown = matrix.render_markdown(index)

    assert index["inventory"][0]["average_cpu_utilization_pct"] == 50.0
    assert index["inventory"][0]["sample_images"] == ["a.png", "b.png"]
    assert index["engine_aggregates"] == [{
        "engine": "onnxtr",
        "cells": 2,
        "images": 4,
        "elapsed_seconds": 6.0,
        "cpu_seconds": 4.0,
        "seconds_per_image": 1.5,
        "average_cpu_utilization_pct": 66.7,
    }]
    assert "Average CPU core utilization" in markdown
    assert "## Sample images" in markdown
    assert "`a.png`, `b.png`" in markdown
    assert "| `onnxtr` | 2 | 4 | 6 | 4 | 66.7% | 1.5 |" in markdown


def test_build_index_keeps_historical_baselines_for_default_cohort():
    config = matrix.MatrixConfig(
        engines=("easyocr",),
        preprocess_modes=("current",),
    )

    index = matrix.build_index([], [], [], config, cuda_available=False)

    assert index["baseline_cells"] == {
        f"{engine}/{preprocess}": value
        for (engine, preprocess), value in matrix.BASELINE_CELLS.items()
    }


def test_build_index_marks_slot_ground_truth_unused_when_ocr_only_is_disabled(
        tmp_path):
    config = _config(tmp_path)
    config.include_ocr_only = False

    index = matrix.build_index([], [], [], config, cuda_available=False)
    markdown = matrix.render_markdown(index)

    assert index["config"]["slot_ground_truth"] is None
    assert "Slot ground truth: not used" in markdown


def test_render_markdown_states_cpu_only_when_no_cuda(tmp_path):
    config = _config(tmp_path)
    index = matrix.build_index([], [], [], config, cuda_available=False)
    markdown = matrix.render_markdown(index)

    assert "CPU only" in markdown
    assert "No OCR-only cells were run" in markdown


def test_write_report_writes_markdown_and_matching_json(tmp_path):
    config = _config(tmp_path)
    index = matrix.build_index([], [], [], config, cuda_available=True)
    report_path = tmp_path / "out" / "matrix"

    md_path, json_path = matrix.write_report(index, report_path)

    assert md_path.read_text(encoding="utf-8").startswith("# OCR engine matrix")
    assert json.loads(json_path.read_text(encoding="utf-8"))["hardware"][
        "cpu_only"] is False


def test_engine_available_reports_tesseract_missing(monkeypatch):
    monkeypatch.setattr(matrix.shutil, "which", lambda _name: None)
    available, reason = matrix.engine_available("tesseract")
    assert available is False
    assert "PATH" in reason


def test_config_ocr_only_engines_defaults_to_supported_engines(tmp_path):
    config = matrix.MatrixConfig(
        engines=("easyocr", "onnxtr", "tesseract"),
        preprocess_modes=("tight",),
    )
    # Tesseract is excluded (needs a binary); EasyOCR and the adapters score
    # slot text, but only the adapters report confidence.
    assert config.ocr_only_engines_for_run() == ("easyocr", "onnxtr")


def test_matrix_supports_pill_neutral_color_normalization(tmp_path, monkeypatch):
    args = matrix.parse_args([
        "--engines", "onnxtr",
        "--preprocess", "tight",
        "--images", "yellow",
        "--gem-ground-truth", "yellow.json",
        "--color-normalization", "pill-neutral",
        "--no-ocr-only",
        "--output-dir", str(tmp_path),
        "--report", str(tmp_path / "report.md"),
    ])
    config = matrix.build_config(args)
    calls = []

    def fake_run(options):
        calls.append(options.color_normalization)
        report = _fake_report(options.engine, options.preprocess)
        report["options"]["color_normalization"] = options.color_normalization
        return report

    monkeypatch.setattr(matrix, "engine_available", lambda _engine: (True, ""))
    monkeypatch.setattr(matrix.runner, "run_experiment", fake_run)

    cells, _skipped, _ocr_cells = matrix.run_matrix(config, log=lambda *_a: None)
    index = matrix.build_index(cells, [], [], config, cuda_available=False)
    markdown = matrix.render_markdown(index)

    assert calls == ["pill-neutral"]
    assert "Color normalization: `pill-neutral`" in markdown


def test_pill_neutral_requires_disabling_ocr_only_cells():
    with pytest.raises(SystemExit):
        matrix.parse_args(["--color-normalization", "pill-neutral"])


def test_write_report_adds_markdown_extension(tmp_path):
    config = _config(tmp_path)
    index = matrix.build_index([], [], [], config, cuda_available=False)

    md_path, json_path = matrix.write_report(index, tmp_path / "report")

    assert md_path.name == "report.md"
    assert json_path.name == "report.json"
    assert md_path.exists() and json_path.exists()


def test_limit_scores_only_the_first_images(tmp_path, monkeypatch):
    gt_path = tmp_path / "gt.json"
    gt_path.write_text(
        '{"per_image": {"a.png": {"red small": 1}, "b.png": {"red small": 2}, '
        '"c.png": {"red small": 3}}}',
        encoding="utf-8",
    )
    options = runner.build_parser().parse_args([
        "--images", str(tmp_path),
        "--ground-truth", str(gt_path),
        "--limit", "2",
    ])
    scored = []
    monkeypatch.setattr(runner.cc, "find_images",
                        lambda _p: ["a.png", "b.png", "c.png"])
    monkeypatch.setattr(runner, "build_recognizer", lambda _o: None)
    monkeypatch.setattr(runner, "build_preprocessor", lambda _o: None)
    monkeypatch.setattr(runner, "resolve_crop_box", lambda *_a: None)
    monkeypatch.setattr(runner, "apply_counter_options",
                        lambda *a, **k: nullcontext(None))

    def fake_count(path, **_kwargs):
        scored.append(path)
        return [], {"red small": 1}

    monkeypatch.setattr(runner.cc, "count_gems", fake_count)

    report = runner.run_experiment(options)

    assert report["summary"]["images"] == 2
    assert len(scored) == 2
