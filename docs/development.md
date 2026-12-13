# Development notes

Tests, the experiment scripts, the Python API, and the open work. The user-facing instructions are in [the README](../README.md) and [the usage notes](./usage.md).

## Tests

```bash
pip install pytest
python -m pytest tests -q
```

The full suite is 227 tests; two of them load pretrained weights and are marked `slow` in `pytest.ini`; they skip themselves when the weights are unavailable. To leave them out:

```bash
python -m pytest tests -q -m "not slow"     # 225 tests
```

What they cover: quantity parsing, the colour and size decision on strips drawn in code, archive extraction (`tests/test_archive.py` builds its own tiny `.zip` and `.7z`, so no 7-Zip program is needed), the ground-truth export, and every experiment script.

Two end-to-end tests run the real detector and OCR:

- `tests/test_samples_fixture.py` runs the pipeline over the committed 8-image subset in `experiments/experiment_files/samples/` and asserts 8/8 exact inventories plus the hard cases (many labels, a single label, six or more labels). This needs no download and no external screenshots.
- `tests/test_pipeline_fixture.py` runs the full hand-labelled 54-image set from `tests/fixtures/holocube_ground_truth.json` when it is on disk, and falls back to the 8-image subset otherwise. Set `HOLOCUBE_DIR` if the screenshots are not in `~/Downloads/holocube`.

## Experiments

`experiments/` holds the comparisons behind the [framework overview](./framework_families.md), the [OCR report](./ocr_experiments.md), and the [segmentation report](./segmentation_experiments.md). Each script imports the production pipeline rather than copying it, so a variant cannot drift from what ships. The production counter also reaches the validated row-aware, panel-detection and pill-neutral helpers through lazy imports; moving those three modules out of `experiments/` is the remaining packaging step.

| Script | What it measures |
|---|---|
| `run_counter_experiments` | The main comparison. One flag changes one variable: OCR engine, preprocessing, crop mode, detector, occupancy, size heuristic, colour bounds, row awareness, colour normalization |
| `ocr_engine_matrix` | Every OCR engine crossed with each preprocessing mode; reports wall time, process CPU time, and per-engine aggregates |
| `ocr_scoring` | Per-slot OCR accuracy, so a misread cannot hide behind correct detection |
| `hsv_sampling` | Per-class HSV bound provenance |
| `panel_detection` | Locate the dialog panel and its rows instead of assuming `CROP_BOX` |
| `run_segmentation_matrix` | Pretrained segmentation masks against the HSV masks, with the same downstream sizing |
| `debug_segmentation` | Stage-by-stage pictures, manifest and `failures.md`; failing samples land under `<model>/<cohort>/fail/` |

`clip_gems`, `row_counting` and `color_normalization` are libraries. `clip_gems` is reached through the experiment runner's `--detector clip`; `row_counting` and `color_normalization` are also reachable from the production CLI through `--row-aware` and `--color-normalization`.

```bash
# CLIP as the gem detector instead of HSV colour masks
python -m experiments.experiment_scripts.run_counter_experiments \
    --detector clip --clip-min-score 0.5 \
    --images experiments/experiment_files/cropped_output \
    --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json

# Every OCR engine against two preprocessing modes, five images per cell
python -m experiments.experiment_scripts.ocr_engine_matrix --limit 5

# Pretrained segmentation masks vs the HSV masks
python -m experiments.experiment_scripts.run_segmentation_matrix

# Stage images, manifest and failures.md; add --all-failures for every failure
python -m experiments.experiment_scripts.debug_segmentation

# Count each quantity row separately, on the hard-coded 1080p crop box
python -m experiments.experiment_scripts.run_counter_experiments \
    --images experiments/experiment_files/color_experiment_inputs/unfiltered \
    --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json \
    --crop-mode fixed --row-aware \
    --output experiments/experiment_files/experiments/unfiltered-rows-fixed.json
```

CLIP needs `torch` and `transformers`. The segmentation runner needs `torchvision`. Every optional engine is imported lazily, so the counter keeps working without them:

```bash
pip install rapidocr                      # RapidOCR, PP-OCRv6 ONNX models, bundled
pip install onnxtr                        # OnnxTR, ONNX text recognition
pip install transformers torch            # SmolDocling-256M-preview
```

All of them download their weights on first use. The recorded numbers are CPU wall-clock on a machine whose NVIDIA driver is older than its CUDA build, so `torch.cuda.is_available()` is `False` and ONNX Runtime falls back to CPU.

The 54-image evaluation set is the author's own captures and is not redistributed, so most of these commands need your own screenshots. The 8-image subset in `samples/` runs from a fresh clone and is what `tests/test_samples_fixture.py` uses.

Results live in `experiments/experiment_files/experiments/`. The reference documents are [the experiment log](./cube_counter_experiments.md), [the framework overview](./framework_families.md), [the OCR experiments](./ocr_experiments.md), [the segmentation experiments](./segmentation_experiments.md), and the [colour normalization results](./color_normalization_experiments.md). The OCR report links all four cohort matrices and their per-image failures; segmentation JSON reports retain per-slot records across all four cohorts. [The report prompt](./report_prompt.md) turns that record into a drafting brief for the course paper.

## Use from Python

The pipeline functions import without running the CLI:

```python
import cube_counter as cc

totals, per_image = cc.run_pipeline(["a.zip", "b.zip"])
totals = cc.apply_extra_gems(totals, {"red small": "2.2k", "blue big": 238})
cc.print_totals(totals)
```

`run_pipeline` never calls `input()`, so it is safe to call from a UI or another script. It only prints progress messages. The optional modes are keyword arguments on the same functions:

```python
totals, per_image = cc.run_pipeline(
    ["Screenshots.zip"], row_aware=True, auto_crop=True, color_normalization="none"
)
```

## Project layout

| Path | Contents |
|---|---|
| `cube_counter.py` | The production counter and CLI |
| `cube_counter.ipynb` | Standalone Colab copy of the pipeline |
| `label_gems.py` | The manual labeller for ground truth |
| `debug_one.py` | Per-image stage dump |
| `1080_macro_scrnsht.ahk` | The AutoHotkey capture macro |
| `experiments/` | Experiment scripts and result files |
| `tests/` | The pytest suite and fixtures |
| `docs/` | This documentation and the experiment reports |
| `plan.md`, `todo.md`, `plan-history.md`, `brainstorm.md` | Working notes for the project itself |

## Open work

[todo.md](../todo.md) holds the current list. The main open items are moving the row-aware/panel helpers out of `experiments/`, the filtered-set row-aware limitation, and the files still missing before submission (`requirements.txt`, `LICENSE`, references). [plan.md](../plan.md) tracks the task breakdown and [plan-history.md](../plan-history.md) records why the plan changed.