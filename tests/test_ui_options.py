import ast
import json
from pathlib import Path

import gradio as gr

import app
import cube_counter


ROOT = Path(__file__).resolve().parents[1]


def _notebook_count_callback(run_pipeline):
    notebook = json.loads((ROOT / "cube_counter.ipynb").read_text(encoding="utf-8"))
    ui_cell = next(cell for cell in notebook["cells"] if cell.get("id") == "f4a48ab3")
    ui_source = "".join(ui_cell["source"])
    tree = ast.parse(ui_source)
    count_function = next(
        node for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "count"
    )
    namespace = {"run_pipeline": run_pipeline, "to_table": lambda totals: totals}
    module = ast.Module(body=[count_function], type_ignores=[])
    exec(compile(module, "cube_counter.ipynb", "exec"), namespace)
    return namespace["count"]


def test_notebook_count_passes_selected_modes():
    seen = []

    def fake_run_pipeline(paths, **options):
        seen.append((paths, options))
        return {"blue big": 40}, {"shot.png": {"blue big": 40}}

    count = _notebook_count_callback(fake_run_pipeline)
    result = count(
        ["shots.zip"],
        row_aware=True,
        auto_crop=True,
        color_normalization="none",
    )
    count(["yellow-filter.zip"], color_normalization="pill-neutral")

    assert seen == [
        (
            ["shots.zip"],
            {
                "row_aware": True,
                "auto_crop": True,
                "color_normalization": "none",
            },
        ),
        (
            ["yellow-filter.zip"],
            {
                "row_aware": False,
                "auto_crop": False,
                "color_normalization": "pill-neutral",
            },
        ),
    ]
    assert result[0] == {"blue big": 40}


def test_app_count_passes_selected_modes(monkeypatch):
    seen = {}

    def fake_run_pipeline(paths, **options):
        seen["paths"] = paths
        seen["options"] = options
        return {"blue big": 40}, {"shot.png": {"blue big": 40}}

    monkeypatch.setattr(app, "run_pipeline", fake_run_pipeline)
    result = app.count(
        ["shots.zip"],
        row_aware=True,
        auto_crop=True,
        color_normalization="none",
    )

    assert seen == {
        "paths": ["shots.zip"],
        "options": {
            "row_aware": True,
            "auto_crop": True,
            "color_normalization": "none",
        },
    }
    assert result[0] == {"blue big": 40}


def test_app_run_pipeline_routes_optional_modes_to_counter(monkeypatch):
    seen = []

    def fake_run_pipeline(sources, **options):
        seen.append((sources, options))
        return {}, {}

    monkeypatch.setattr(cube_counter, "run_pipeline", fake_run_pipeline)

    app.run_pipeline(
        ["shots.zip"],
        row_aware=True,
        auto_crop=True,
        color_normalization="none",
    )
    app.run_pipeline(["yellow-filter.zip"], color_normalization="pill-neutral")

    assert seen == [
        (
            ["shots.zip"],
            {
                "crop": True,
                "debug": False,
                "row_aware": True,
                "auto_crop": True,
                "color_normalization": "none",
            },
        ),
        (
            ["yellow-filter.zip"],
            {
                "crop": True,
                "debug": False,
                "row_aware": False,
                "auto_crop": False,
                "color_normalization": "pill-neutral",
            },
        ),
    ]


def test_count_callbacks_report_incompatible_modes(monkeypatch):
    def unexpected_run_pipeline(*args, **kwargs):
        raise AssertionError("incompatible options must be rejected before counting")

    monkeypatch.setattr(app, "run_pipeline", unexpected_run_pipeline)
    app_result = app.count(
        ["shots.zip"],
        row_aware=True,
        color_normalization="pill-neutral",
    )
    notebook_count = _notebook_count_callback(unexpected_run_pipeline)
    notebook_result = notebook_count(
        ["shots.zip"],
        row_aware=True,
        color_normalization="pill-neutral",
    )

    assert "cannot be combined" in app_result[2]
    assert "cannot be combined" in notebook_result[2]


# --- Plain image uploads ------------------------------------------------------

IMAGE_PATHS = ["Screenshot (237).png", "Screenshot (238).jpg"]


def test_app_count_passes_uploaded_images_through_unchanged(monkeypatch):
    seen = {}

    def fake_run_pipeline(paths, **options):
        seen["paths"] = paths
        return {"blue big": 40}, {path: {"blue big": 40} for path in paths}

    monkeypatch.setattr(app, "run_pipeline", fake_run_pipeline)
    result = app.count(IMAGE_PATHS)

    assert seen["paths"] == IMAGE_PATHS
    assert result[0] == {"blue big": 40}
    assert "Counted gems from 2 screenshot(s)." == result[2]


def test_app_count_unwraps_gradio_uploaded_file_objects(monkeypatch):
    """gr.File hands the callback FileData objects (with .name), not plain paths."""
    class Uploaded:
        def __init__(self, name):
            self.name = name

    seen = {}
    monkeypatch.setattr(
        app, "run_pipeline",
        lambda paths, **options: seen.update(paths=paths) or ({}, {}),
    )

    app.count([Uploaded(p) for p in IMAGE_PATHS])

    assert seen["paths"] == IMAGE_PATHS


def test_notebook_count_passes_uploaded_images_through_unchanged():
    seen = {}
    count = _notebook_count_callback(
        lambda paths, **options: seen.update(paths=paths) or ({}, {})
    )

    count(IMAGE_PATHS)

    assert seen["paths"] == IMAGE_PATHS


def test_file_widget_accepts_screenshots_and_archives():
    file_inputs = [block for block in app.app.blocks.values() if isinstance(block, gr.File)]

    assert len(file_inputs) == 1
    widget = file_inputs[0]
    assert widget.file_count == "multiple"
    for extension in (".zip", ".7z", ".png", ".jpg", ".jpeg", ".bmp"):
        assert extension in widget.file_types
    assert widget.label == "Screenshots or zips"
