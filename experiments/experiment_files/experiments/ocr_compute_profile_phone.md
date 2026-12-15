# OCR engine matrix

> **CPU only.** Every timing below comes from CPU inference: this machine has no usable CUDA device (`torch.cuda.is_available()` is False; torch is a CUDA 13 build, the driver reports 12.4).

> Timings are wall-clock and machine-load dependent, and models are loaded once for the whole matrix, so a cell run here is usually faster than the same cell run on its own in a fresh process. Compare accuracy across cells; read seconds as rough cost, not a fixed benchmark.

- Images: `experiments/experiment_files/different_resolution/2048x921` (first 2)
- Gem ground truth: `experiments/experiment_files/different_resolution/2048x921/diff_res_ground_truth.json`
- Slot ground truth: not used (inventory-level scoring only)
- Crop mode: `panel`; row-aware: True
- Color normalization: `none`

## Sample images

`phone_holodori_237.jpeg`, `phone_holodori_257.jpeg`

## End-to-end inventory accuracy and cost

| Engine | Preprocess | Exact images | Mismatched labels | Absolute error | Wall seconds | CPU seconds | Avg CPU core use | s/image |
|---|---|---|---|---|---|---|---|---|
| `onnxtr` | `current` | 0/2 | 8 | 6815 | 0.189 | 3.27 | 1736.4% | 0.0945 |
| `onnxtr` | `tight` | 0/2 | 4 | 50600 | 0.198 | 4.83 | 2441.8% | 0.099 |
| `rapidocr` | `current` | 1/2 | 1 | 999 | 0.874 | 24.6 | 2820.1% | 0.437 |
| `rapidocr` | `tight` | 2/2 | 0 | 0 | 0.255 | 6.97 | 2734.7% | 0.128 |
| `easyocr` | `current` | 2/2 | 0 | 0 | 1.31 | 33.9 | 2594.4% | 0.654 |
| `easyocr` | `tight` | 2/2 | 0 | 0 | 0.367 | 6.46 | 1760.4% | 0.183 |
| `smoldocling` | `current` | 2/2 | 0 | 0 | 35.8 | 632 | 1766.1% | 17.9 |
| `smoldocling` | `tight` | 2/2 | 0 | 0 | 28.7 | 627 | 2183.8% | 14.4 |

## Per-engine aggregate across preprocessing modes

| Engine | Cells | Images | Total wall seconds | Total CPU seconds | Average CPU core utilization | Average wall s/image |
|---|---:|---:|---:|---:|---:|---:|
| `easyocr` | 2 | 4 | 1.68 | 40.4 | 2411.9% | 0.419 |
| `onnxtr` | 2 | 4 | 0.387 | 8.11 | 2095.1% | 0.0968 |
| `rapidocr` | 2 | 4 | 1.13 | 31.6 | 2800.4% | 0.282 |
| `smoldocling` | 2 | 4 | 64.5 | 1.26e+03 | 1951.9% | 16.1 |

CPU time is process CPU time across the full cell, including model initialization and preprocessing. Average CPU core utilization is process CPU time divided by wall time; multithreaded runs can exceed 100%. Wall time is the elapsed time for the cell.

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
