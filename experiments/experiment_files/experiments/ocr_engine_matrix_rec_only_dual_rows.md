# OCR engine matrix

> **CPU only.** Every timing below comes from CPU inference: this machine has no usable CUDA device (`torch.cuda.is_available()` is False; torch is a CUDA 13 build, the driver reports 12.4).

> Timings are wall-clock and machine-load dependent, and models are loaded once for the whole matrix, so a cell run here is usually faster than the same cell run on its own in a fresh process. Compare accuracy across cells; read seconds as rough cost, not a fixed benchmark.

- Images: `experiments/experiment_files/dual_row`
- Gem ground truth: `experiments/experiment_files/dual_row/dual_row_ground_truth.json`
- Slot ground truth: not used (inventory-level scoring only)
- Crop mode: `fixed`; row-aware: True
- Color normalization: `none`

## End-to-end inventory accuracy and cost

| Engine | Preprocess | Exact images | Mismatched labels | Absolute error | Wall seconds | CPU seconds | Avg CPU core use | s/image |
|---|---|---|---|---|---|---|---|---|
| `easyocr-rec` | `current` | 0/3 | 23 | 43819848 | 0.475 | 7.72 | 1626.8% | 0.158 |
| `easyocr-rec` | `tight` | 0/3 | 16 | 345006 | 0.368 | 6.19 | 1681.2% | 0.123 |
| `rapidocr-rec` | `current` | 2/3 | 1 | 1000 | 0.57 | 6.3 | 1105.0% | 0.19 |
| `rapidocr-rec` | `tight` | 3/3 | 0 | 0 | 0.218 | 5.29 | 2424.7% | 0.0727 |

## Per-engine aggregate across preprocessing modes

| Engine | Cells | Images | Total wall seconds | Total CPU seconds | Average CPU core utilization | Average wall s/image |
|---|---:|---:|---:|---:|---:|---:|
| `easyocr-rec` | 2 | 6 | 0.843 | 13.9 | 1651.1% | 0.141 |
| `rapidocr-rec` | 2 | 6 | 0.788 | 11.6 | 1471.6% | 0.131 |

CPU time is process CPU time across the full cell, including model initialization and preprocessing. Average CPU core utilization is process CPU time divided by wall time; multithreaded runs can exceed 100%. Wall time is the elapsed time for the cell.

## OCR-level slot accuracy

No OCR-only cells were run (`--no-ocr-only`).

## Per-failure detail

No slot-level OCR failures.

Inventory failures (end-to-end):

| Engine | Preprocess | Image | Mismatches |
|---|---|---|---|
| `easyocr-rec` | `current` | Screenshot (391).png | blue big: 8559 vs 85; blue small: 773000 vs 1300; green big: 7750759 vs 50; green small: 7540359 vs 540; red big: 774005 vs 400; red small: 75000 vs 4500; yellow big: 66039 vs 60; yellow small: 7000 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (392).png | blue big: 776059 vs 160; blue small: 77800 vs 1800; green big: 75059 vs 50; green small: 8605 vs 860; red big: 77755 vs 175; red small: 775000 vs 1500; yellow small: 6059 vs 60 |
| `easyocr-rec` | `current` | Screenshot (394).png | blue big: 7785599 vs 135; blue small: 776000 vs 1600; green big: 7750759 vs 50; green small: 7860359 vs 860; red big: 6535 vs 5; red small: 730559 vs 305; yellow big: 68559 vs 85; yellow small: 67300 vs 1300 |
| `easyocr-rec` | `tight` | Screenshot (391).png | blue small: 61300 vs 1300; green big: 1509 vs 50; green small: 25409 vs 540; red big: 24009 vs 400; red small: 24500 vs 4500 |
| `easyocr-rec` | `tight` | Screenshot (392).png | blue big: 61609 vs 160; green big: 150 vs 50; green small: 8609 vs 860; red big: 21758 vs 175; red small: 11500 vs 1500; yellow small: 609 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (394).png | blue big: 61359 vs 135; green big: 1509 vs 50; green small: 28609 vs 860; red big: 458 vs 5; red small: 23059 vs 305 |
| `rapidocr-rec` | `current` | Screenshot (391).png | yellow small: 0 vs 1000 |

## Baseline check
