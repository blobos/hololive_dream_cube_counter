# OCR engine matrix

> **CPU only.** Every timing below comes from CPU inference: this machine has no usable CUDA device (`torch.cuda.is_available()` is False; torch is a CUDA 13 build, the driver reports 12.4).

> Timings are wall-clock and machine-load dependent, and models are loaded once for the whole matrix, so a cell run here is usually faster than the same cell run on its own in a fresh process. Compare accuracy across cells; read seconds as rough cost, not a fixed benchmark.

- Images: `experiments/experiment_files/color_experiment_inputs/yellow_filter`
- Gem ground truth: `experiments/experiment_files/color_experiment_labels/yellow_filter_ground_truth.json`
- Slot ground truth: not used (inventory-level scoring only)
- Crop mode: `fixed`; row-aware: False
- Color normalization: `pill-neutral`

## End-to-end inventory accuracy and cost

| Engine | Preprocess | Exact images | Mismatched labels | Absolute error | Seconds | s/image |
|---|---|---|---|---|---|---|
| `onnxtr` | `current` | 42/54 | 15 | 6112 | 2.11 | 0.0391 |
| `onnxtr` | `tight` | 41/54 | 17 | 147383 | 2.56 | 0.0474 |
| `rapidocr` | `current` | 53/54 | 1 | 500 | 75.4 | 1.4 |
| `rapidocr` | `tight` | 54/54 | 0 | 0 | 3.21 | 0.0595 |
| `easyocr` | `current` | 54/54 | 0 | 0 | 11.1 | 0.206 |
| `easyocr` | `tight` | 54/54 | 0 | 0 | 3.61 | 0.0669 |
| `smoldocling` | `current` | 54/54 | 0 | 0 | 338 | 6.26 |
| `smoldocling` | `tight` | 54/54 | 0 | 0 | 331 | 6.12 |

## OCR-level slot accuracy

No OCR-only cells were run (`--no-ocr-only`).

## Per-failure detail

No slot-level OCR failures.

Inventory failures (end-to-end):

| Engine | Preprocess | Image | Mismatches |
|---|---|---|---|
| `onnxtr` | `current` | Screenshot (124).png | red small: 4000 vs 4100; yellow big: 0 vs 35; yellow small: 0 vs 1000 |
| `onnxtr` | `current` | Screenshot (125).png | red small: 4000 vs 4100 |
| `onnxtr` | `current` | Screenshot (126).png | yellow big: 0 vs 10 |
| `onnxtr` | `current` | Screenshot (127).png | red small: 4000 vs 4100 |
| `onnxtr` | `current` | Screenshot (129).png | yellow small: 0 vs 40 |
| `onnxtr` | `current` | Screenshot (132).png | yellow big: 0 vs 35 |
| `onnxtr` | `current` | Screenshot (133).png | yellow big: 0 vs 35; yellow small: 10 vs 610 |
| `onnxtr` | `current` | Screenshot (134).png | yellow small: 1 vs 1000 |
| `onnxtr` | `current` | Screenshot (136).png | yellow small: 0 vs 1000 |
| `onnxtr` | `current` | Screenshot (137).png | yellow small: 1 vs 1000 |
| `onnxtr` | `current` | Screenshot (138).png | yellow small: 1 vs 1000 |
| `onnxtr` | `current` | Screenshot (142).png | yellow small: 0 vs 60 |
| `onnxtr` | `tight` | Screenshot (124).png | red small: 41000 vs 4100; yellow big: 0 vs 35; yellow small: 0 vs 1000 |
| `onnxtr` | `tight` | Screenshot (125).png | red small: 41000 vs 4100 |
| `onnxtr` | `tight` | Screenshot (126).png | blue small: 18000 vs 1800; yellow big: 0 vs 10 |
| `onnxtr` | `tight` | Screenshot (127).png | red small: 41000 vs 4100 |
| `onnxtr` | `tight` | Screenshot (128).png | blue small: 17000 vs 1700 |
| `onnxtr` | `tight` | Screenshot (129).png | yellow small: 0 vs 40 |
| `onnxtr` | `tight` | Screenshot (132).png | yellow big: 0 vs 35 |
| `onnxtr` | `tight` | Screenshot (133).png | yellow big: 0 vs 35 |
| `onnxtr` | `tight` | Screenshot (134).png | yellow small: 1 vs 1000 |
| `onnxtr` | `tight` | Screenshot (136).png | yellow big: 36 vs 35; yellow small: 0 vs 1000 |
| `onnxtr` | `tight` | Screenshot (137).png | yellow small: 1 vs 1000 |
| `onnxtr` | `tight` | Screenshot (138).png | yellow small: 1 vs 1000 |
| `onnxtr` | `tight` | Screenshot (139).png | yellow big: 40 vs 10 |
| `rapidocr` | `current` | Screenshot (144).png | yellow small: 560 vs 60 |

## Baseline check
