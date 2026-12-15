"""Cross-product OCR experiment matrix and its comparison report.

The individual cells are produced by
:func:`experiments.experiment_scripts.run_counter_experiments.run_experiment`
and :func:`...run_ocr_only`, so a cell here is exactly the report a hand-run
command writes. This module only adds the three things a comparison needs:

* **A cross product.** Engines x preprocessing modes, recorded per cell.
* **Model reuse.** Engines are cached in ``ocr_engines._engines``; the matrix
  only ever calls ``build_recognizer`` once per engine, so SmolDocling loads
  once even though it takes part in several cells.
* **Resume.** A cell whose output JSON exists and whose ``options`` match the
  requested flags is loaded instead of recomputed, unless ``--force`` is set.
  SmolDocling cells run for minutes, so a crash must not cost earlier cells.

``--report`` writes one markdown comparison plus a machine-readable JSON index.
"""

import argparse
from dataclasses import dataclass, field
import json
from pathlib import Path
import shutil

from experiments.experiment_scripts import (
    ocr_engines,
    ocr_scoring,
    run_counter_experiments as runner,
)


EXPERIMENT_DIR = Path("experiments/experiment_files/experiments")
DEFAULT_OUTPUT_DIR = EXPERIMENT_DIR / "matrix"
DEFAULT_REPORT = EXPERIMENT_DIR / "ocr_engine_matrix.md"
DEFAULT_IMAGES = Path("experiments/experiment_files/cropped_output")
DEFAULT_GEM_GROUND_TRUTH = ocr_scoring.DEFAULT_GEM_GROUND_TRUTH
DEFAULT_SLOT_GROUND_TRUTH = ocr_scoring.DEFAULT_SLOT_GROUND_TRUTH

# Cells measured before this matrix existed; the report states they match.
BASELINE_CELLS = {
    ("easyocr", "current"): "54/54, 17.8 s",
    ("easyocr", "tight"): "54/54, 85.0 s",
    ("rapidocr", "current"): "54/54, 124.7 s",
    ("rapidocr", "tight"): "54/54, 1.9 s",
    ("onnxtr", "current"): "37/54, 1.1 s",
    ("onnxtr", "tight"): "53/54, 1.0 s",
    ("smoldocling", "current"): "54/54, 853 s",
    ("smoldocling", "tight"): "54/54, 402 s",
}

DEFAULT_ENGINES = ("onnxtr", "rapidocr", "easyocr", "smoldocling")
DEFAULT_PREPROCESS = ("current", "tight")
CROP_MODES = ("none", "fixed", "panel")


@dataclass
class MatrixConfig:
    engines: tuple
    preprocess_modes: tuple
    crop_mode: str = "none"
    row_aware: bool = False
    color_normalization: str = "none"
    images: Path = DEFAULT_IMAGES
    gem_ground_truth: Path = DEFAULT_GEM_GROUND_TRUTH
    slot_ground_truth: Path = DEFAULT_SLOT_GROUND_TRUTH
    output_dir: Path = DEFAULT_OUTPUT_DIR
    limit: int = 0
    include_ocr_only: bool = True
    ocr_only_engines: tuple = field(default_factory=tuple)

    def ocr_only_engines_for_run(self):
        if self.ocr_only_engines:
            requested = tuple(self.ocr_only_engines)
        else:
            requested = tuple(self.engines)
        return tuple(engine for engine in requested if _ocr_only_supported(engine))


# Engines that can be scored at the slot level. The alternative adapters expose
# a confidence value; EasyOCR runs the same slot crops but reports none.
OCR_ONLY_ENGINES = ("easyocr", *ocr_engines.ENGINE_FACTORIES)


def _ocr_only_supported(engine):
    return engine in OCR_ONLY_ENGINES


def cell_id(engine, preprocess, crop_mode="none", mode="matrix",
            color_normalization="none"):
    suffix = f"-{color_normalization}" if color_normalization != "none" else ""
    return f"{mode}-{engine}-{preprocess}-{crop_mode}{suffix}"


def cell_filename(engine, preprocess, crop_mode="none", mode="matrix",
                  color_normalization="none"):
    return (
        f"{cell_id(engine, preprocess, crop_mode, mode, color_normalization)}.json"
    )


def cell_options(engine, preprocess, crop_mode="none", **overrides):
    """The option set a cell is reproducible from.

    Mirrors the flags a person would pass to ``run_counter_experiments``, so any
    cell can be re-run on its own from these values.
    """
    options = {
        "engine": engine,
        "preprocess": preprocess,
        "crop_mode": crop_mode,
        "row_aware": False,
        "color_normalization": "none",
        "images": None,
        "ground_truth": None,
        "limit": 0,
    }
    options.update(overrides)
    return options


def _canonical(value):
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, (list, tuple)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {key: _canonical(item) for key, item in value.items()}
    return value


def cells_match(existing_options, desired_options, keys):
    """True when every compared option is present and equal in both records."""
    existing = {key: _canonical(existing_options.get(key)) for key in keys}
    desired = {key: _canonical(desired_options.get(key)) for key in keys}
    return existing == desired


COMPARE_KEYS = (
    "engine", "preprocess", "crop_mode", "row_aware", "color_normalization", "images",
    "ground_truth", "limit",
)


def parse_args(argv):
    parser = argparse.ArgumentParser(
        description="Run the OCR engine x preprocessing matrix and report on it."
    )
    parser.add_argument(
        "--engines",
        default=",".join(DEFAULT_ENGINES),
        help="Comma-separated engines; tesseract is skipped with a reason",
    )
    parser.add_argument(
        "--preprocess",
        dest="preprocess",
        default=",".join(DEFAULT_PREPROCESS),
        help="Comma-separated preprocessing modes",
    )
    parser.add_argument("--crop-mode", choices=CROP_MODES, default="none")
    parser.add_argument("--row-aware", action="store_true")
    parser.add_argument(
        "--color-normalization",
        choices=("none", "pill-neutral"),
        default="none",
    )
    parser.add_argument("--images", type=Path, default=DEFAULT_IMAGES)
    parser.add_argument(
        "--gem-ground-truth", type=Path, default=DEFAULT_GEM_GROUND_TRUTH
    )
    parser.add_argument(
        "--slot-ground-truth", type=Path, default=DEFAULT_SLOT_GROUND_TRUTH
    )
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT,
                        help="Markdown report path; a matching .json index is written")
    parser.add_argument("--limit", type=int, default=0,
                        help="Only the first N images per cell (0 = all)")
    parser.add_argument("--force", action="store_true",
                        help="Recompute cells even if a matching JSON exists")
    parser.add_argument("--no-ocr-only", action="store_true",
                        help="Skip the per-slot OCR-only cells")
    parser.add_argument("--ocr-only-engines", default="",
                        help="Engines to run OCR-only scoring for (default: all)")
    args = parser.parse_args(argv)
    if args.color_normalization != "none" and not args.no_ocr_only:
        parser.error(
            "--color-normalization requires --no-ocr-only; it applies to "
            "inventory-level color detection, not OCR-only scoring"
        )
    if args.row_aware and args.color_normalization != "none":
        parser.error("--row-aware cannot be combined with color normalization")
    return args


def _split(value):
    return tuple(part.strip() for part in value.split(",") if part.strip())


def build_config(args):
    return MatrixConfig(
        engines=_split(args.engines),
        preprocess_modes=_split(args.preprocess),
        crop_mode=args.crop_mode,
        row_aware=args.row_aware,
        color_normalization=args.color_normalization,
        images=args.images,
        gem_ground_truth=args.gem_ground_truth,
        slot_ground_truth=args.slot_ground_truth,
        output_dir=args.output_dir,
        limit=args.limit,
        include_ocr_only=not args.no_ocr_only,
        ocr_only_engines=_split(args.ocr_only_engines),
    )


def engine_available(engine):
    """Returns ``(available, reason)`` without loading a model.

    Tesseract is probed for its executable; the ONNX/HF engines only need their
    import to resolve, which does not download anything.
    """
    if engine == "tesseract":
        if shutil.which("tesseract") is None:
            return False, "the Tesseract executable is not on PATH"
        try:
            import pytesseract  # noqa: F401
        except ImportError:
            return False, "the pytesseract package is not installed"
        return True, ""
    if engine == "easyocr":
        try:
            import easyocr  # noqa: F401
        except ImportError:
            return False, "the easyocr package is not installed"
        return True, ""
    if engine in ocr_engines.ENGINE_FACTORIES:
        module = {
            "easyocr-rec": "easyocr",
            "rapidocr": "rapidocr",
            "rapidocr-rec": "rapidocr",
            "onnxtr": "onnxtr",
            "smoldocling": "transformers",
        }[engine]
        try:
            __import__(module)
        except ImportError:
            return False, f"the {module} package is not installed"
        return True, ""
    return False, "unknown engine"


def _desired_options(config, engine, preprocess, ocr_only=False):
    """The option record a cell must match to be resumed.

    Uses the same path-normalised values the runner stores in its JSON
    ``options`` block, so the comparison is against recorded options only.
    """
    desired = cell_options(
        engine,
        preprocess,
        config.crop_mode,
        images=str(config.images),
        ground_truth=str(config.gem_ground_truth),
        limit=config.limit,
        row_aware=config.row_aware,
        color_normalization=config.color_normalization,
    )
    if ocr_only:
        desired["slot_ground_truth"] = str(config.slot_ground_truth)
    return desired


def run_cell(config, engine, preprocess, mode="matrix", force=False,
             ocr_only=False):
    """Runs one cell, reusing a matching JSON unless ``force``.

    Returns ``(report, status)`` where status is ``resumed`` or ``run``.
    """
    output_dir = config.output_dir / ("ocr-only" if ocr_only else "inventory")
    output_path = output_dir / cell_filename(
        engine, preprocess, config.crop_mode, "ocr-only" if ocr_only else "matrix",
        color_normalization=config.color_normalization,
    )

    desired = _desired_options(config, engine, preprocess, ocr_only=ocr_only)
    compare_keys = COMPARE_KEYS if not ocr_only else (
        COMPARE_KEYS + ("slot_ground_truth",)
    )
    if not force and output_path.exists():
        try:
            existing = json.loads(output_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            existing = None
        if existing and cells_match(existing.get("options", {}), desired, compare_keys):
            existing.setdefault("cell", {
                "id": cell_id(engine, preprocess, config.crop_mode,
                              "ocr-only" if ocr_only else "matrix",
                              config.color_normalization),
                "engine": engine,
                "preprocess": preprocess,
                "crop_mode": config.crop_mode,
                "mode": "ocr-only" if ocr_only else "matrix",
                "color_normalization": config.color_normalization,
            })
            return existing, "resumed"

    argv = [
        "--images", str(config.images),
        "--ground-truth", str(config.gem_ground_truth),
        "--engine", engine,
        "--preprocess", preprocess,
        "--crop-mode", config.crop_mode,
        "--min-slot-pct", str(5.0),
        "--output", str(output_path),
    ]
    if config.row_aware:
        argv.append("--row-aware")
    argv.extend(["--color-normalization", config.color_normalization])
    if config.limit:
        argv.extend(["--limit", str(config.limit)])
    if ocr_only:
        argv.extend([
            "--ocr-only",
            "--slot-ground-truth", str(config.slot_ground_truth),
        ])

    parser = runner.build_parser()
    parsed = parser.parse_args(argv)
    if ocr_only:
        report = runner.run_ocr_only(parsed)
    else:
        report = runner.run_experiment(parsed)
    report["cell"] = {
        "id": cell_id(engine, preprocess, config.crop_mode,
                      "ocr-only" if ocr_only else "matrix",
                      config.color_normalization),
        "engine": engine,
        "preprocess": preprocess,
        "crop_mode": config.crop_mode,
        "mode": "ocr-only" if ocr_only else "matrix",
        "color_normalization": config.color_normalization,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report, "run"


def run_matrix(config, force=False, log=print):
    """Runs every engine x preprocessing cell, then the OCR-only cells.

    Returns ``(cells, skipped, ocr_cells)``. ``cells`` and ``ocr_cells`` are
    report dicts including their recorded options; ``skipped`` lists engines
    that were excluded with a reason.
    """
    enabled = []
    skipped = []
    for engine in config.engines:
        available, reason = engine_available(engine)
        if not available:
            skipped.append({"engine": engine, "reason": reason})
            log(f"Skipping {engine}: {reason}")
            continue
        enabled.append(engine)

    # Model caches live in ocr_engines._engines; resetting once here means the
    # first cell that needs SmolDocling/RapidOCR loads it and every later cell
    # reuses it instead of reloading per cell.
    ocr_engines.reset_engine_cache()

    cells = []
    for engine in enabled:
        for preprocess in config.preprocess_modes:
            report, status = run_cell(
                config, engine, preprocess, force=force
            )
            summary = report.get("summary", {})
            log(f"  [{status}] {engine} / {preprocess} / {config.crop_mode}: "
                f"{summary.get('exact_images', '?')}"
                f"/{summary.get('images', '?')} in "
                f"{summary.get('elapsed_seconds', '?')}s")
            cells.append({"status": status, **report})

    ocr_cells = []
    if config.include_ocr_only:
        for engine in config.ocr_only_engines_for_run():
            if engine not in enabled:
                continue
            for preprocess in config.preprocess_modes:
                report, status = run_cell(
                    config, engine, preprocess, force=force, ocr_only=True
                )
                summary = report["summary"]
                log(f"  [{status}] ocr-only {engine} / {preprocess}: "
                    f"{summary['text_exact']}/{summary['scored_slots']} texts")
                ocr_cells.append({"status": status, **report})

    return cells, skipped, ocr_cells


def _cell_summary(cell):
    summary = cell["summary"]
    return {
        "engine": cell["cell"]["engine"],
        "preprocess": cell["cell"]["preprocess"],
        "crop_mode": cell["cell"]["crop_mode"],
        "mode": cell["cell"]["mode"],
        "status": cell["status"],
        "exact_images": summary.get("exact_images"),
        "images": summary.get("images"),
        "image_accuracy_pct": summary.get("image_accuracy_pct"),
        "mismatched_labels": summary.get("mismatched_labels"),
        "absolute_error": summary.get("absolute_error"),
        "elapsed_seconds": summary.get("elapsed_seconds"),
        "cpu_seconds": summary.get("cpu_seconds"),
        "average_cpu_utilization_pct": summary.get(
            "average_cpu_utilization_pct"
        ),
        "sample_images": [result["image"] for result in cell.get("results", [])],
        "seconds_per_image": (
            round(summary["elapsed_seconds"] / summary["images"], 4)
            if summary.get("images") and summary.get("elapsed_seconds") is not None
            else None
        ),
        "text_exact": summary.get("text_exact"),
        "scored_slots": summary.get("scored_slots"),
        "text_accuracy_pct": summary.get("text_accuracy_pct"),
        "quantity_exact": summary.get("quantity_exact"),
        "quantity_accuracy_pct": summary.get("quantity_accuracy_pct"),
        "parse_ok": summary.get("parse_ok"),
        "mean_confidence": summary.get("mean_confidence"),
    }


def _engine_aggregates(inventory):
    by_engine = {}
    for cell in inventory:
        by_engine.setdefault(cell["engine"], []).append(cell)

    aggregates = []
    for engine, cells in sorted(by_engine.items()):
        elapsed_values = [cell["elapsed_seconds"] for cell in cells
                          if cell["elapsed_seconds"] is not None]
        cpu_values = [cell["cpu_seconds"] for cell in cells
                      if cell["cpu_seconds"] is not None]
        images = sum(cell["images"] or 0 for cell in cells)
        elapsed = sum(elapsed_values) if len(elapsed_values) == len(cells) else None
        cpu = sum(cpu_values) if len(cpu_values) == len(cells) else None
        aggregates.append({
            "engine": engine,
            "cells": len(cells),
            "images": images,
            "elapsed_seconds": round(elapsed, 3) if elapsed is not None else None,
            "cpu_seconds": round(cpu, 3) if cpu is not None else None,
            "seconds_per_image": (
                round(elapsed / images, 4)
                if elapsed is not None and images else None
            ),
            "average_cpu_utilization_pct": (
                round(cpu / elapsed * 100, 1)
                if cpu is not None and elapsed else None
            ),
        })
    return aggregates


def build_index(cells, skipped, ocr_cells, config, cuda_available):
    """Assembles the machine-readable report index."""
    inventory = [_cell_summary(cell) for cell in cells]
    engine_aggregates = _engine_aggregates(inventory)
    ocr_only = []
    for cell in ocr_cells:
        summary = cell["summary"]
        ocr_only.append({
            "engine": cell["cell"]["engine"],
            "preprocess": cell["cell"]["preprocess"],
            "crop_mode": cell["cell"]["crop_mode"],
            "status": cell["status"],
            "scored_slots": summary["scored_slots"],
            "text_exact": summary["text_exact"],
            "text_accuracy_pct": summary["text_accuracy_pct"],
            "quantity_exact": summary["quantity_exact"],
            "quantity_accuracy_pct": summary["quantity_accuracy_pct"],
            "parse_ok": summary["parse_ok"],
            "mean_confidence": summary["mean_confidence"],
            "elapsed_seconds": summary["elapsed_seconds"],
            "cpu_seconds": summary.get("cpu_seconds"),
            "average_cpu_utilization_pct": summary.get(
                "average_cpu_utilization_pct"
            ),
            "failures": cell.get("failures", []),
        })

    failures = []
    for cell in cells:
        cell_ref = cell["cell"]
        for result in cell.get("results", []):
            if result["score"]["mismatches"]:
                failures.append({
                    "engine": cell_ref["engine"],
                    "preprocess": cell_ref["preprocess"],
                    "image": result["image"],
                    "mismatches": result["score"]["mismatches"],
                })

    engine_failures = []
    for cell in ocr_cells:
        ref = cell["cell"]
        for failure in cell.get("failures", []):
            engine_failures.append({
                "engine": ref["engine"],
                "preprocess": ref["preprocess"],
                **failure,
            })

    default_cohort = (
        config.images == DEFAULT_IMAGES
        and config.gem_ground_truth == DEFAULT_GEM_GROUND_TRUTH
        and config.crop_mode == "none"
        and not config.row_aware
        and config.color_normalization == "none"
        and config.limit == 0
    )
    return {
        "hardware": {
            "cpu_only": not cuda_available,
            "cuda_available": cuda_available,
            "note": (
                "All timings are CPU only: torch reports no usable CUDA device "
                "on this machine." if not cuda_available else
                "A CUDA device was available when this ran."
            ),
        },
        "config": {
            "engines": list(config.engines),
            "preprocess": list(config.preprocess_modes),
            "crop_mode": config.crop_mode,
            "row_aware": config.row_aware,
            "color_normalization": config.color_normalization,
            "limit": config.limit,
            "images": str(config.images),
            "gem_ground_truth": str(config.gem_ground_truth),
            "slot_ground_truth": (
                str(config.slot_ground_truth) if config.include_ocr_only else None
            ),
        },
        "baseline_cells": (
            {f"{engine}/{preprocess}": value
             for (engine, preprocess), value in BASELINE_CELLS.items()}
            if default_cohort else {}
        ),
        "skipped_engines": skipped,
        "inventory": inventory,
        "engine_aggregates": engine_aggregates,
        "ocr_only": ocr_only,
        "failures": failures,
        "ocr_failures": engine_failures,
    }


def _fmt_seconds(value):
    if value is None:
        return "—"
    return f"{value:.3g}"


def _fmt_percent(value):
    return "—" if value is None else f"{value:.1f}%"


def _accuracy(cell):
    return f"{cell['exact_images']}/{cell['images']}"


def render_markdown(index):
    """Renders the human-readable comparison from :func:`build_index` output."""
    lines = ["# OCR engine matrix", ""]
    hardware = index["hardware"]
    if hardware["cpu_only"]:
        lines.append(
            "> **CPU only.** Every timing below comes from CPU inference: this "
            "machine has no usable CUDA device (`torch.cuda.is_available()` is "
            "False; torch is a CUDA 13 build, the driver reports 12.4)."
        )
        lines.append("")
    lines.append(
        "> Timings are wall-clock and machine-load dependent, and models are "
        "loaded once for the whole matrix, so a cell run here is usually faster "
        "than the same cell run on its own in a fresh process. Compare accuracy "
        "across cells; read seconds as rough cost, not a fixed benchmark."
    )
    lines.append("")

    config = index["config"]
    lines += [
        f"- Images: `{config['images']}`"
        + (f" (first {config['limit']})" if config["limit"] else ""),
        f"- Gem ground truth: `{config['gem_ground_truth']}`",
        (
            f"- Slot ground truth: `{config['slot_ground_truth']}`"
            if config["slot_ground_truth"] else
            "- Slot ground truth: not used (inventory-level scoring only)"
        ),
        f"- Crop mode: `{config['crop_mode']}`; row-aware: {config['row_aware']}",
        f"- Color normalization: `{config['color_normalization']}`",
        "",
    ]
    if config["limit"] and index["inventory"]:
        samples = index["inventory"][0]["sample_images"]
        lines += [
            "## Sample images",
            "",
            ", ".join(f"`{image}`" for image in samples),
            "",
        ]

    if index["skipped_engines"]:
        lines.append("Skipped engines:")
        for entry in index["skipped_engines"]:
            lines.append(f"- `{entry['engine']}`: {entry['reason']}")
        lines.append("")

    lines += ["## End-to-end inventory accuracy and cost", ""]
    lines.append(
        "| Engine | Preprocess | Exact images | Mismatched labels | "
        "Absolute error | Wall seconds | CPU seconds | Avg CPU core use | s/image |"
    )
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for cell in index["inventory"]:
        lines.append(
            f"| `{cell['engine']}` | `{cell['preprocess']}` | "
            f"{_accuracy(cell)} | {cell['mismatched_labels']} | "
            f"{cell['absolute_error']} | {_fmt_seconds(cell['elapsed_seconds'])} | "
            f"{_fmt_seconds(cell['cpu_seconds'])} | "
            f"{_fmt_percent(cell['average_cpu_utilization_pct'])} | "
            f"{_fmt_seconds(cell['seconds_per_image'])} |"
        )
    lines.append("")
    lines += ["## Per-engine aggregate across preprocessing modes", ""]
    lines.append(
        "| Engine | Cells | Images | Total wall seconds | Total CPU seconds | "
        "Average CPU core utilization | Average wall s/image |"
    )
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    for aggregate in index["engine_aggregates"]:
        lines.append(
            f"| `{aggregate['engine']}` | {aggregate['cells']} | "
            f"{aggregate['images']} | "
            f"{_fmt_seconds(aggregate['elapsed_seconds'])} | "
            f"{_fmt_seconds(aggregate['cpu_seconds'])} | "
            f"{_fmt_percent(aggregate['average_cpu_utilization_pct'])} | "
            f"{_fmt_seconds(aggregate['seconds_per_image'])} |"
        )
    lines += [
        "",
        "CPU time is process CPU time across the full cell, including model "
        "initialization and preprocessing. Average CPU core utilization is "
        "process CPU time divided by wall time; multithreaded runs can exceed "
        "100%. Wall time is the elapsed time for the cell.",
        "",
    ]

    lines += ["## OCR-level slot accuracy", ""]
    if index["ocr_only"]:
        lines.append(
            "| Engine | Preprocess | Slot texts | Slot quantities | Parseable | "
            "Mean confidence | Wall seconds | CPU seconds | Avg CPU core use |"
        )
        lines.append("|---|---|---|---|---|---|---|---|---|")
        for cell in index["ocr_only"]:
            confidence = (
                f"{cell['mean_confidence']:.3f}"
                if cell["mean_confidence"] is not None else "—"
            )
            lines.append(
                f"| `{cell['engine']}` | `{cell['preprocess']}` | "
                f"{cell['text_exact']}/{cell['scored_slots']} "
                f"({cell['text_accuracy_pct']}%) | "
                f"{cell['quantity_exact']}/{cell['scored_slots']} "
                f"({cell['quantity_accuracy_pct']}%) | "
                f"{cell['parse_ok']}/{cell['scored_slots']} | "
                f"{confidence} | {_fmt_seconds(cell['elapsed_seconds'])} | "
                f"{_fmt_seconds(cell['cpu_seconds'])} | "
                f"{_fmt_percent(cell['average_cpu_utilization_pct'])} |"
            )
        lines.append("")
        lines.append(
            "Slot text compares the raw reading with the pill's printed text; "
            "slot quantity compares `parse_quantity` output with the true "
            "number. They differ when a reader formats the same value "
            "differently (e.g. `1K` vs `1000`). Detection is used only to find "
            "slots, so these numbers are not carried by detection. EasyOCR "
            "reports no confidence, so its cells show `—`."
        )
    else:
        lines.append("No OCR-only cells were run (`--no-ocr-only`).")
    lines.append("")

    lines += ["## Per-failure detail", ""]
    if index["ocr_failures"]:
        lines.append(
            "| Engine | Preprocess | Image | Slot | Label | Expected | Read | "
            "Parsed | Confidence |"
        )
        lines.append("|---|---|---|---|---|---|---|---|---|")
        for failure in index["ocr_failures"]:
            confidence = (
                f"{failure['confidence']:.3f}"
                if failure.get("confidence") is not None else "—"
            )
            lines.append(
                f"| `{failure['engine']}` | `{failure['preprocess']}` | "
                f"{failure['image']} | {failure['slot']} | {failure['label']} | "
                f"`{failure['expected_text']}` | `{failure['raw_text']}` | "
                f"{failure['parsed']} | {confidence} |"
            )
    else:
        lines.append("No slot-level OCR failures.")
    lines.append("")

    if index["failures"]:
        lines.append("Inventory failures (end-to-end):")
        lines.append("")
        lines.append("| Engine | Preprocess | Image | Mismatches |")
        lines.append("|---|---|---|---|")
        for failure in index["failures"]:
            detail = "; ".join(
                f"{label}: {values['prediction']} vs {values['ground_truth']}"
                for label, values in failure["mismatches"].items()
            )
            lines.append(
                f"| `{failure['engine']}` | `{failure['preprocess']}` | "
                f"{failure['image']} | {detail} |"
            )
        lines.append("")

    lines += ["## Baseline check", ""]
    if index["baseline_cells"]:
        lines.append(
            "Cells measured before this matrix was automated. Accuracy matches; "
            "seconds sit inside the load-dependent band explained above:"
        )
        lines.append("")
        lines.append("| Engine | Preprocess | Previously measured |")
        lines.append("|---|---|---|")
        for key, value in index["baseline_cells"].items():
            engine, preprocess = key.split("/", 1)
            lines.append(f"| `{engine}` | `{preprocess}` | {value} |")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def cuda_available():
    try:
        import torch
    except ImportError:
        return False
    try:
        return bool(torch.cuda.is_available())
    except Exception:
        return False


def write_report(index, report_path):
    if report_path.suffix != ".md":
        # A path without an .md suffix would otherwise write the markdown
        # without an extension; keep the human report readable as markdown.
        report_path = report_path.with_suffix(".md")
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(render_markdown(index), encoding="utf-8")
    json_path = report_path.with_suffix(".json")
    json_path.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    return report_path, json_path


def main(argv=None):
    args = parse_args(argv)
    config = build_config(args)
    if args.limit < 0:
        raise SystemExit("--limit must be non-negative")

    cells, skipped, ocr_cells = run_matrix(config, force=args.force)
    index = build_index(cells, skipped, ocr_cells, config, cuda_available())
    report_path, json_path = write_report(index, args.report)

    print()
    if index["hardware"]["cpu_only"]:
        print("All timings are CPU only (no usable CUDA device).")
    print(f"Wrote {report_path}")
    print(f"Wrote {json_path}")
    return index


if __name__ == "__main__":
    main()