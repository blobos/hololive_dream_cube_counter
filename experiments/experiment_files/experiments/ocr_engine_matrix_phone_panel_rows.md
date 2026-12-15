# OCR engine matrix

> **CPU only.** Every timing below comes from CPU inference: this machine has no usable CUDA device (`torch.cuda.is_available()` is False; torch is a CUDA 13 build, the driver reports 12.4).

> Timings are wall-clock and machine-load dependent, and models are loaded once for the whole matrix, so a cell run here is usually faster than the same cell run on its own in a fresh process. Compare accuracy across cells; read seconds as rough cost, not a fixed benchmark.

- Images: `experiments/experiment_files/different_resolution/2048x921`
- Gem ground truth: `experiments/experiment_files/different_resolution/2048x921/diff_res_ground_truth.json`
- Slot ground truth: not used (inventory-level scoring only)
- Crop mode: `panel`; row-aware: True
- Color normalization: `none`

## End-to-end inventory accuracy and cost

| Engine | Preprocess | Exact images | Mismatched labels | Absolute error | Seconds | s/image |
|---|---|---|---|---|---|---|
| `onnxtr` | `current` | 0/2 | 8 | 6815 | 0.223 | 0.112 |
| `onnxtr` | `tight` | 0/2 | 4 | 50600 | 0.213 | 0.106 |
| `rapidocr` | `current` | 1/2 | 1 | 999 | 1.03 | 0.515 |
| `rapidocr` | `tight` | 2/2 | 0 | 0 | 0.273 | 0.137 |
| `easyocr` | `current` | 2/2 | 0 | 0 | 1.58 | 0.79 |
| `easyocr` | `tight` | 2/2 | 0 | 0 | 0.29 | 0.145 |
| `smoldocling` | `current` | 2/2 | 0 | 0 | 38.7 | 19.4 |
| `smoldocling` | `tight` | 2/2 | 0 | 0 | 29.3 | 14.6 |

## OCR-level slot accuracy

No OCR-only cells were run (`--no-ocr-only`).

## Per-failure detail

No slot-level OCR failures.

Inventory failures (end-to-end):

| Engine | Preprocess | Image | Mismatches |
|---|---|---|---|
| `onnxtr` | `current` | phone_holodori_237.jpeg | blue big: 5 vs 85; blue small: 1 vs 1300; red big: 32 vs 325; red small: 1000 vs 4100; yellow big: 20 vs 60; yellow small: 0 vs 1000 |
| `onnxtr` | `current` | phone_holodori_257.jpeg | yellow big: 38 vs 35; yellow small: 0 vs 1000 |
| `onnxtr` | `tight` | phone_holodori_237.jpeg | blue small: 13000 vs 1300; red small: 41000 vs 4100; yellow small: 0 vs 1000 |
| `onnxtr` | `tight` | phone_holodori_257.jpeg | yellow small: 0 vs 1000 |
| `rapidocr` | `current` | phone_holodori_237.jpeg | yellow small: 1 vs 1000 |

## Baseline check
