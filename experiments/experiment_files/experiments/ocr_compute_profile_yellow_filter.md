# OCR engine matrix

> **CPU only.** Every timing below comes from CPU inference: this machine has no usable CUDA device (`torch.cuda.is_available()` is False; torch is a CUDA 13 build, the driver reports 12.4).

> Timings are wall-clock and machine-load dependent, and models are loaded once for the whole matrix, so a cell run here is usually faster than the same cell run on its own in a fresh process. Compare accuracy across cells; read seconds as rough cost, not a fixed benchmark.

- Images: `experiments/experiment_files/color_experiment_inputs/yellow_filter` (first 2)
- Gem ground truth: `experiments/experiment_files/color_experiment_labels/yellow_filter_ground_truth.json`
- Slot ground truth: not used (inventory-level scoring only)
- Crop mode: `fixed`; row-aware: False
- Color normalization: `pill-neutral`

## Sample images

`Screenshot (124).png`, `Screenshot (125).png`

## End-to-end inventory accuracy and cost

| Engine | Preprocess | Exact images | Mismatched labels | Absolute error | Wall seconds | CPU seconds | Avg CPU core use | s/image |
|---|---|---|---|---|---|---|---|---|
| `onnxtr` | `current` | 0/2 | 4 | 1235 | 0.116 | 1.85 | 1601.0% | 0.058 |
| `onnxtr` | `tight` | 0/2 | 4 | 74835 | 0.091 | 2.19 | 2400.4% | 0.0455 |
| `rapidocr` | `current` | 2/2 | 0 | 0 | 5.25 | 155 | 2950.4% | 2.62 |
| `rapidocr` | `tight` | 2/2 | 0 | 0 | 0.737 | 22.1 | 3001.3% | 0.368 |
| `easyocr` | `current` | 2/2 | 0 | 0 | 1.45 | 39.3 | 2706.4% | 0.727 |
| `easyocr` | `tight` | 2/2 | 0 | 0 | 0.222 | 3.82 | 1719.6% | 0.111 |
| `smoldocling` | `current` | 2/2 | 0 | 0 | 30.8 | 526 | 1706.7% | 15.4 |
| `smoldocling` | `tight` | 2/2 | 0 | 0 | 23.7 | 519 | 2186.6% | 11.9 |

## Per-engine aggregate across preprocessing modes

| Engine | Cells | Images | Total wall seconds | Total CPU seconds | Average CPU core utilization | Average wall s/image |
|---|---:|---:|---:|---:|---:|---:|
| `easyocr` | 2 | 4 | 1.68 | 43.1 | 2575.7% | 0.419 |
| `onnxtr` | 2 | 4 | 0.207 | 4.04 | 1953.1% | 0.0518 |
| `rapidocr` | 2 | 4 | 5.99 | 177 | 2956.8% | 1.5 |
| `smoldocling` | 2 | 4 | 54.5 | 1.04e+03 | 1915.4% | 13.6 |

CPU time is process CPU time across the full cell, including model initialization and preprocessing. Average CPU core utilization is process CPU time divided by wall time; multithreaded runs can exceed 100%. Wall time is the elapsed time for the cell.

## OCR-level slot accuracy

No OCR-only cells were run (`--no-ocr-only`).

## Per-failure detail

No slot-level OCR failures.

Inventory failures (end-to-end):

| Engine | Preprocess | Image | Mismatches |
|---|---|---|---|
| `onnxtr` | `current` | Screenshot (124).png | red small: 4000 vs 4100; yellow big: 0 vs 35; yellow small: 0 vs 1000 |
| `onnxtr` | `current` | Screenshot (125).png | red small: 4000 vs 4100 |
| `onnxtr` | `tight` | Screenshot (124).png | red small: 41000 vs 4100; yellow big: 0 vs 35; yellow small: 0 vs 1000 |
| `onnxtr` | `tight` | Screenshot (125).png | red small: 41000 vs 4100 |

## Baseline check
