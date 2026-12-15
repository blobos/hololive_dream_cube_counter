# OCR engine matrix

> **CPU only.** Every timing below comes from CPU inference: this machine has no usable CUDA device (`torch.cuda.is_available()` is False; torch is a CUDA 13 build, the driver reports 12.4).

> Timings are wall-clock and machine-load dependent, and models are loaded once for the whole matrix, so a cell run here is usually faster than the same cell run on its own in a fresh process. Compare accuracy across cells; read seconds as rough cost, not a fixed benchmark.

- Images: `experiments/experiment_files/different_resolution/2048x921`
- Gem ground truth: `experiments/experiment_files/different_resolution/2048x921/diff_res_ground_truth.json`
- Slot ground truth: not used (inventory-level scoring only)
- Crop mode: `panel`; row-aware: True
- Color normalization: `none`

## End-to-end inventory accuracy and cost

| Engine | Preprocess | Exact images | Mismatched labels | Absolute error | Wall seconds | CPU seconds | Avg CPU core use | s/image |
|---|---|---|---|---|---|---|---|---|
| `easyocr-rec` | `current` | 0/2 | 11 | 189774 | 0.323 | 3.92 | 1213.9% | 0.162 |
| `easyocr-rec` | `tight` | 0/2 | 4 | 62659 | 0.257 | 3.02 | 1171.9% | 0.129 |
| `rapidocr-rec` | `current` | 1/2 | 1 | 999 | 0.549 | 4.47 | 814.0% | 0.275 |
| `rapidocr-rec` | `tight` | 2/2 | 0 | 0 | 0.175 | 4.19 | 2396.8% | 0.0875 |

## Per-engine aggregate across preprocessing modes

| Engine | Cells | Images | Total wall seconds | Total CPU seconds | Average CPU core utilization | Average wall s/image |
|---|---:|---:|---:|---:|---:|---:|
| `easyocr-rec` | 2 | 4 | 0.58 | 6.93 | 1195.7% | 0.145 |
| `rapidocr-rec` | 2 | 4 | 0.724 | 8.67 | 1197.1% | 0.181 |

CPU time is process CPU time across the full cell, including model initialization and preprocessing. Average CPU core utilization is process CPU time divided by wall time; multithreaded runs can exceed 100%. Wall time is the elapsed time for the cell.

## OCR-level slot accuracy

No OCR-only cells were run (`--no-ocr-only`).

## Per-failure detail

No slot-level OCR failures.

Inventory failures (end-to-end):

| Engine | Preprocess | Image | Mismatches |
|---|---|---|---|
| `easyocr-rec` | `current` | phone_holodori_237.jpeg | blue big: 8559 vs 85; blue small: 73000 vs 1300; green small: 77006 vs 100; red big: 3255 vs 325; red small: 7000 vs 4100; yellow big: 6059 vs 60; yellow small: 7000 vs 1000 |
| `easyocr-rec` | `current` | phone_holodori_257.jpeg | green big: 505 vs 50; green small: 5406 vs 540; yellow big: 3579 vs 35; yellow small: 7000 vs 1000 |
| `easyocr-rec` | `tight` | phone_holodori_237.jpeg | red small: 64100 vs 4100; yellow big: 1 vs 60 |
| `easyocr-rec` | `tight` | phone_holodori_257.jpeg | green small: 2540 vs 540; yellow big: 635 vs 35 |
| `rapidocr-rec` | `current` | phone_holodori_237.jpeg | yellow small: 1 vs 1000 |

## Baseline check
