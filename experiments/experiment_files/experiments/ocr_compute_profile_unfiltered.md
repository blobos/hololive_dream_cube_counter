# OCR engine matrix

> **CPU only.** Every timing below comes from CPU inference: this machine has no usable CUDA device (`torch.cuda.is_available()` is False; torch is a CUDA 13 build, the driver reports 12.4).

> Timings are wall-clock and machine-load dependent, and models are loaded once for the whole matrix, so a cell run here is usually faster than the same cell run on its own in a fresh process. Compare accuracy across cells; read seconds as rough cost, not a fixed benchmark.

- Images: `experiments/experiment_files/cropped_output` (first 2)
- Gem ground truth: `experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json`
- Slot ground truth: not used (inventory-level scoring only)
- Crop mode: `none`; row-aware: False
- Color normalization: `none`

## Sample images

`Screenshot (237).png`, `Screenshot (238).png`

## End-to-end inventory accuracy and cost

| Engine | Preprocess | Exact images | Mismatched labels | Absolute error | Wall seconds | CPU seconds | Avg CPU core use | s/image |
|---|---|---|---|---|---|---|---|---|
| `onnxtr` | `current` | 2/2 | 0 | 0 | 0.04 | 0.707 | 1784.8% | 0.02 |
| `onnxtr` | `tight` | 2/2 | 0 | 0 | 0.014 | 0.338 | 2414.0% | 0.007 |
| `rapidocr` | `current` | 2/2 | 0 | 0 | 1.4 | 37.8 | 2689.4% | 0.702 |
| `rapidocr` | `tight` | 2/2 | 0 | 0 | 0.87 | 25 | 2872.1% | 0.435 |
| `easyocr` | `current` | 2/2 | 0 | 0 | 1.02 | 21.3 | 2076.9% | 0.511 |
| `easyocr` | `tight` | 2/2 | 0 | 0 | 0.055 | 1.3 | 2363.3% | 0.0275 |
| `smoldocling` | `current` | 2/2 | 0 | 0 | 12.6 | 119 | 943.7% | 6.31 |
| `smoldocling` | `tight` | 2/2 | 0 | 0 | 5.37 | 118 | 2205.3% | 2.68 |

## Per-engine aggregate across preprocessing modes

| Engine | Cells | Images | Total wall seconds | Total CPU seconds | Average CPU core utilization | Average wall s/image |
|---|---:|---:|---:|---:|---:|---:|
| `easyocr` | 2 | 4 | 1.08 | 22.5 | 2091.7% | 0.27 |
| `onnxtr` | 2 | 4 | 0.054 | 1.04 | 1935.2% | 0.0135 |
| `rapidocr` | 2 | 4 | 2.27 | 62.7 | 2759.2% | 0.569 |
| `smoldocling` | 2 | 4 | 18 | 237 | 1320.1% | 4.5 |

CPU time is process CPU time across the full cell, including model initialization and preprocessing. Average CPU core utilization is process CPU time divided by wall time; multithreaded runs can exceed 100%. Wall time is the elapsed time for the cell.

## OCR-level slot accuracy

No OCR-only cells were run (`--no-ocr-only`).

## Per-failure detail

No slot-level OCR failures.

## Baseline check
