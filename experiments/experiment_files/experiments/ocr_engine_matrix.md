# OCR engine matrix

> **CPU only.** Every timing below comes from CPU inference: this machine has no usable CUDA device (`torch.cuda.is_available()` is False; torch is a CUDA 13 build, the driver reports 12.4).

> Timings are wall-clock and machine-load dependent, and models are loaded once for the whole matrix, so a cell run here is usually faster than the same cell run on its own in a fresh process. Compare accuracy across cells; read seconds as rough cost, not a fixed benchmark.

- Images: `experiments/experiment_files/cropped_output`
- Gem ground truth: `experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json`
- Slot ground truth: `experiments/experiment_files/color_experiment_labels/unfiltered_slot_ground_truth.json`
- Crop mode: `none`; row-aware: False

## End-to-end inventory accuracy and cost

| Engine | Preprocess | Exact images | Mismatched labels | Absolute error | Seconds | s/image |
|---|---|---|---|---|---|---|
| `onnxtr` | `current` | 37/54 | 18 | 97740 | 0.693 | 0.0128 |
| `onnxtr` | `tight` | 53/54 | 1 | 9900 | 0.601 | 0.0111 |
| `rapidocr` | `current` | 54/54 | 0 | 0 | 83.4 | 1.54 |
| `rapidocr` | `tight` | 54/54 | 0 | 0 | 2.05 | 0.0379 |
| `easyocr` | `current` | 54/54 | 0 | 0 | 11.7 | 0.217 |
| `easyocr` | `tight` | 54/54 | 0 | 0 | 2.42 | 0.0448 |
| `smoldocling` | `current` | 54/54 | 0 | 0 | 675 | 12.5 |
| `smoldocling` | `tight` | 54/54 | 0 | 0 | 646 | 12 |

## OCR-level slot accuracy

| Engine | Preprocess | Slot texts | Slot quantities | Parseable | Mean confidence | Seconds |
|---|---|---|---|---|---|---|
| `onnxtr` | `current` | 116/136 (85.29%) | 118/136 (86.76%) | 125/136 | 0.825 | 0.617 |
| `onnxtr` | `tight` | 135/136 (99.26%) | 135/136 (99.26%) | 136/136 | 0.959 | 0.651 |
| `rapidocr` | `current` | 136/136 (100.0%) | 136/136 (100.0%) | 136/136 | 0.995 | 1.46 |
| `rapidocr` | `tight` | 136/136 (100.0%) | 136/136 (100.0%) | 136/136 | 1.000 | 0.855 |
| `easyocr` | `current` | 136/136 (100.0%) | 136/136 (100.0%) | 136/136 | — | 17.3 |
| `easyocr` | `tight` | 136/136 (100.0%) | 136/136 (100.0%) | 136/136 | — | 5.89 |
| `smoldocling` | `current` | 136/136 (100.0%) | 136/136 (100.0%) | 136/136 | 0.901 | 424 |
| `smoldocling` | `tight` | 136/136 (100.0%) | 136/136 (100.0%) | 136/136 | 0.907 | 414 |

Slot text compares the raw reading with the pill's printed text; slot quantity compares `parse_quantity` output with the true number. They differ when a reader formats the same value differently (e.g. `1K` vs `1000`). Detection is used only to find slots, so these numbers are not carried by detection. EasyOCR reports no confidence, so its cells show `—`.

## Per-failure detail

| Engine | Preprocess | Image | Slot | Label | Expected | Read | Parsed | Confidence |
|---|---|---|---|---|---|---|---|---|
| `onnxtr` | `current` | Screenshot (239).png | 1 | yellow small | `1K` | `CK` | 0 | 0.582 |
| `onnxtr` | `current` | Screenshot (242).png | 1 | green big | `50` | `80` | 80 | 0.483 |
| `onnxtr` | `current` | Screenshot (243).png | 3 | red small | `1K` | `CK` | 0 | 0.798 |
| `onnxtr` | `current` | Screenshot (245).png | 1 | yellow small | `1K` | `CK` | 0 | 0.601 |
| `onnxtr` | `current` | Screenshot (248).png | 1 | green big | `50` | `80` | 80 | 0.435 |
| `onnxtr` | `current` | Screenshot (250).png | 1 | green big | `50` | `80` | 80 | 0.472 |
| `onnxtr` | `current` | Screenshot (251).png | 0 | red small | `4.4K` | `44K` | 44000 | 0.867 |
| `onnxtr` | `current` | Screenshot (257).png | 0 | red small | `4.1K` | `41K` | 41000 | 0.697 |
| `onnxtr` | `current` | Screenshot (257).png | 3 | yellow small | `1.1K` | `CLK)` | 0 | 0.222 |
| `onnxtr` | `current` | Screenshot (260).png | 3 | yellow small | `1.1K` | `CMK)` | 0 | 0.213 |
| `onnxtr` | `current` | Screenshot (276).png | 1 | yellow small | `1K` | `CK` | 0 | 0.551 |
| `onnxtr` | `current` | Screenshot (278).png | 1 | yellow small | `1K` | `CK` | 0 | 0.614 |
| `onnxtr` | `current` | Screenshot (282).png | 2 | green big | `50` | `s0` | 0 | 0.635 |
| `onnxtr` | `current` | Screenshot (283).png | 0 | blue small | `1.2K` | `12K` | 12000 | 0.550 |
| `onnxtr` | `current` | Screenshot (284).png | 1 | yellow small | `1K` | `CK` | 0 | 0.582 |
| `onnxtr` | `current` | Screenshot (285).png | 1 | yellow small | `1K` | `CK` | 0 | 0.590 |
| `onnxtr` | `current` | Screenshot (286).png | 1 | yellow small | `1.1K` | `1K` | 1000 | 0.507 |
| `onnxtr` | `current` | Screenshot (326).png | 1 | yellow small | `1K` | `CK` | 0 | 0.558 |
| `onnxtr` | `tight` | Screenshot (286).png | 1 | yellow small | `1.1K` | `11K` | 11000 | 0.535 |

Inventory failures (end-to-end):

| Engine | Preprocess | Image | Mismatches |
|---|---|---|---|
| `onnxtr` | `current` | Screenshot (239).png | yellow small: 0 vs 1000 |
| `onnxtr` | `current` | Screenshot (242).png | green big: 80 vs 50 |
| `onnxtr` | `current` | Screenshot (243).png | red small: 0 vs 1000 |
| `onnxtr` | `current` | Screenshot (245).png | yellow small: 0 vs 1000 |
| `onnxtr` | `current` | Screenshot (248).png | green big: 80 vs 50 |
| `onnxtr` | `current` | Screenshot (250).png | green big: 80 vs 50 |
| `onnxtr` | `current` | Screenshot (251).png | red small: 44000 vs 4400 |
| `onnxtr` | `current` | Screenshot (257).png | red small: 41000 vs 4100; yellow small: 0 vs 1100 |
| `onnxtr` | `current` | Screenshot (260).png | yellow small: 0 vs 1100 |
| `onnxtr` | `current` | Screenshot (276).png | yellow small: 0 vs 1000 |
| `onnxtr` | `current` | Screenshot (278).png | yellow small: 0 vs 1000 |
| `onnxtr` | `current` | Screenshot (282).png | green big: 0 vs 50 |
| `onnxtr` | `current` | Screenshot (283).png | blue small: 12000 vs 1200 |
| `onnxtr` | `current` | Screenshot (284).png | yellow small: 0 vs 1000 |
| `onnxtr` | `current` | Screenshot (285).png | yellow small: 0 vs 1000 |
| `onnxtr` | `current` | Screenshot (286).png | yellow small: 1000 vs 1100 |
| `onnxtr` | `current` | Screenshot (326).png | yellow small: 0 vs 1000 |
| `onnxtr` | `tight` | Screenshot (286).png | yellow small: 11000 vs 1100 |

## Baseline check

Cells measured before this matrix was automated. Accuracy matches; seconds sit inside the load-dependent band explained above:

| Engine | Preprocess | Previously measured |
|---|---|---|
| `easyocr` | `current` | 54/54, 17.8 s |
| `easyocr` | `tight` | 54/54, 85.0 s |
| `rapidocr` | `current` | 54/54, 124.7 s |
| `rapidocr` | `tight` | 54/54, 1.9 s |
| `onnxtr` | `current` | 37/54, 1.1 s |
| `onnxtr` | `tight` | 53/54, 1.0 s |
| `smoldocling` | `current` | 54/54, 853 s |
| `smoldocling` | `tight` | 54/54, 402 s |
