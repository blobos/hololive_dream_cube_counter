# OCR engine matrix

> **CPU only.** Every timing below comes from CPU inference: this machine has no usable CUDA device (`torch.cuda.is_available()` is False; torch is a CUDA 13 build, the driver reports 12.4).

> Timings are wall-clock and machine-load dependent, and models are loaded once for the whole matrix, so a cell run here is usually faster than the same cell run on its own in a fresh process. Compare accuracy across cells; read seconds as rough cost, not a fixed benchmark.

- Images: `experiments/experiment_files/dual_row` (first 2)
- Gem ground truth: `experiments/experiment_files/dual_row/dual_row_ground_truth.json`
- Slot ground truth: not used (inventory-level scoring only)
- Crop mode: `fixed`; row-aware: True
- Color normalization: `none`

## Sample images

`Screenshot (391).png`, `Screenshot (392).png`

## End-to-end inventory accuracy and cost

| Engine | Preprocess | Exact images | Mismatched labels | Absolute error | Wall seconds | CPU seconds | Avg CPU core use | s/image |
|---|---|---|---|---|---|---|---|---|
| `onnxtr` | `current` | 0/2 | 6 | 15477 | 0.169 | 3.06 | 1810.9% | 0.0845 |
| `onnxtr` | `tight` | 2/2 | 0 | 0 | 0.154 | 3.75 | 2430.7% | 0.077 |
| `rapidocr` | `current` | 2/2 | 0 | 0 | 7.98 | 238 | 2985.7% | 3.99 |
| `rapidocr` | `tight` | 2/2 | 0 | 0 | 1.06 | 30.7 | 2906.6% | 0.528 |
| `easyocr` | `current` | 2/2 | 0 | 0 | 1.72 | 45.5 | 2643.3% | 0.861 |
| `easyocr` | `tight` | 2/2 | 0 | 0 | 0.374 | 7.54 | 2015.5% | 0.187 |
| `smoldocling` | `current` | 2/2 | 0 | 0 | 45.8 | 853 | 1863.0% | 22.9 |
| `smoldocling` | `tight` | 2/2 | 0 | 0 | 38.9 | 853 | 2194.6% | 19.4 |

## Per-engine aggregate across preprocessing modes

| Engine | Cells | Images | Total wall seconds | Total CPU seconds | Average CPU core utilization | Average wall s/image |
|---|---:|---:|---:|---:|---:|---:|
| `easyocr` | 2 | 4 | 2.1 | 53 | 2531.9% | 0.524 |
| `onnxtr` | 2 | 4 | 0.323 | 6.82 | 2110.2% | 0.0808 |
| `rapidocr` | 2 | 4 | 9.04 | 269 | 2976.5% | 2.26 |
| `smoldocling` | 2 | 4 | 84.7 | 1.71e+03 | 2015.3% | 21.2 |

CPU time is process CPU time across the full cell, including model initialization and preprocessing. Average CPU core utilization is process CPU time divided by wall time; multithreaded runs can exceed 100%. Wall time is the elapsed time for the cell.

## OCR-level slot accuracy

No OCR-only cells were run (`--no-ocr-only`).

## Per-failure detail

No slot-level OCR failures.

Inventory failures (end-to-end):

| Engine | Preprocess | Image | Mismatches |
|---|---|---|---|
| `onnxtr` | `current` | Screenshot (391).png | blue small: 13000 vs 1300; yellow big: 2 vs 60; yellow small: 0 vs 1000 |
| `onnxtr` | `current` | Screenshot (392).png | blue small: 1 vs 1800; green small: 0 vs 860; yellow small: 0 vs 60 |

## Baseline check
