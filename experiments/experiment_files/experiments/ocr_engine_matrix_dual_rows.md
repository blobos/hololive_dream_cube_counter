# OCR engine matrix

> **CPU only.** Every timing below comes from CPU inference: this machine has no usable CUDA device (`torch.cuda.is_available()` is False; torch is a CUDA 13 build, the driver reports 12.4).

> Timings are wall-clock and machine-load dependent, and models are loaded once for the whole matrix, so a cell run here is usually faster than the same cell run on its own in a fresh process. Compare accuracy across cells; read seconds as rough cost, not a fixed benchmark.

- Images: `experiments/experiment_files/dual_row`
- Gem ground truth: `experiments/experiment_files/dual_row/dual_row_ground_truth.json`
- Slot ground truth: not used (inventory-level scoring only)
- Crop mode: `fixed`; row-aware: True
- Color normalization: `none`

## End-to-end inventory accuracy and cost

| Engine | Preprocess | Exact images | Mismatched labels | Absolute error | Seconds | s/image |
|---|---|---|---|---|---|---|
| `onnxtr` | `current` | 0/3 | 10 | 27309 | 0.207 | 0.069 |
| `onnxtr` | `tight` | 3/3 | 0 | 0 | 0.176 | 0.0587 |
| `rapidocr` | `current` | 2/3 | 1 | 50 | 14.3 | 4.76 |
| `rapidocr` | `tight` | 3/3 | 0 | 0 | 1.09 | 0.365 |
| `easyocr` | `current` | 3/3 | 0 | 0 | 2.57 | 0.856 |
| `easyocr` | `tight` | 3/3 | 0 | 0 | 0.486 | 0.162 |
| `smoldocling` | `current` | 3/3 | 0 | 0 | 66.7 | 22.2 |
| `smoldocling` | `tight` | 3/3 | 0 | 0 | 59.6 | 19.9 |

## OCR-level slot accuracy

No OCR-only cells were run (`--no-ocr-only`).

## Per-failure detail

No slot-level OCR failures.

Inventory failures (end-to-end):

| Engine | Preprocess | Image | Mismatches |
|---|---|---|---|
| `onnxtr` | `current` | Screenshot (391).png | blue small: 13000 vs 1300; yellow big: 2 vs 60; yellow small: 0 vs 1000 |
| `onnxtr` | `current` | Screenshot (392).png | blue small: 1 vs 1800; green small: 0 vs 860; yellow small: 0 vs 60 |
| `onnxtr` | `current` | Screenshot (394).png | green big: 0 vs 50; red big: 3 vs 5; yellow big: 5 vs 85; yellow small: 13000 vs 1300 |
| `rapidocr` | `current` | Screenshot (394).png | red big: 55 vs 5 |

## Baseline check
