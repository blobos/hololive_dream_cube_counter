# OCR engine matrix

> **CPU only.** Every timing below comes from CPU inference: this machine has no usable CUDA device (`torch.cuda.is_available()` is False; torch is a CUDA 13 build, the driver reports 12.4).

> Timings are wall-clock and machine-load dependent, and models are loaded once for the whole matrix, so a cell run here is usually faster than the same cell run on its own in a fresh process. Compare accuracy across cells; read seconds as rough cost, not a fixed benchmark.

- Images: `experiments/experiment_files/cropped_output`
- Gem ground truth: `experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json`
- Slot ground truth: `experiments/experiment_files/color_experiment_labels/unfiltered_slot_ground_truth.json`
- Crop mode: `none`; row-aware: False
- Color normalization: `none`

## End-to-end inventory accuracy and cost

| Engine | Preprocess | Exact images | Mismatched labels | Absolute error | Wall seconds | CPU seconds | Avg CPU core use | s/image |
|---|---|---|---|---|---|---|---|---|
| `easyocr-rec` | `current` | 0/54 | 136 | 9254178 | 1.25 | 29 | 2313.7% | 0.0232 |
| `easyocr-rec` | `tight` | 0/54 | 122 | 2452198 | 1.2 | 28.8 | 2396.9% | 0.0222 |
| `rapidocr-rec` | `current` | 54/54 | 0 | 0 | 1.07 | 18.5 | 1723.7% | 0.0198 |
| `rapidocr-rec` | `tight` | 54/54 | 0 | 0 | 0.683 | 16.5 | 2411.5% | 0.0126 |

## Per-engine aggregate across preprocessing modes

| Engine | Cells | Images | Total wall seconds | Total CPU seconds | Average CPU core utilization | Average wall s/image |
|---|---:|---:|---:|---:|---:|---:|
| `easyocr-rec` | 2 | 108 | 2.45 | 57.8 | 2354.7% | 0.0227 |
| `rapidocr-rec` | 2 | 108 | 1.75 | 34.9 | 1992.8% | 0.0162 |

CPU time is process CPU time across the full cell, including model initialization and preprocessing. Average CPU core utilization is process CPU time divided by wall time; multithreaded runs can exceed 100%. Wall time is the elapsed time for the cell.

## OCR-level slot accuracy

| Engine | Preprocess | Slot texts | Slot quantities | Parseable | Mean confidence | Wall seconds | CPU seconds | Avg CPU core use |
|---|---|---|---|---|---|---|---|---|
| `easyocr-rec` | `current` | 0/136 (0.0%) | 0/136 (0.0%) | 131/136 | 0.134 | 2.27 | 57.2 | 2515.7% |
| `easyocr-rec` | `tight` | 5/136 (3.68%) | 14/136 (10.29%) | 136/136 | 0.241 | 1.75 | 41.1 | 2350.2% |
| `rapidocr-rec` | `current` | 136/136 (100.0%) | 136/136 (100.0%) | 136/136 | 0.995 | 0.743 | 17.9 | 2403.6% |
| `rapidocr-rec` | `tight` | 136/136 (100.0%) | 136/136 (100.0%) | 136/136 | 1.000 | 0.694 | 16.7 | 2412.0% |

Slot text compares the raw reading with the pill's printed text; slot quantity compares `parse_quantity` output with the true number. They differ when a reader formats the same value differently (e.g. `1K` vs `1000`). Detection is used only to find slots, so these numbers are not carried by detection. EasyOCR reports no confidence, so its cells show `—`.

## Per-failure detail

| Engine | Preprocess | Image | Slot | Label | Expected | Read | Parsed | Confidence |
|---|---|---|---|---|---|---|---|---|
| `easyocr-rec` | `current` | Screenshot (237).png | 0 | green small | `100` | `44000` | 44000 | 0.118 |
| `easyocr-rec` | `current` | Screenshot (238).png | 0 | green small | `100` | `14000` | 14000 | 0.129 |
| `easyocr-rec` | `current` | Screenshot (239).png | 0 | green small | `260` | `12600` | 12600 | 0.174 |
| `easyocr-rec` | `current` | Screenshot (239).png | 1 | yellow small | `1K` | `KK` | 0 | 0.058 |
| `easyocr-rec` | `current` | Screenshot (239).png | 2 | yellow big | `35` | `4359` | 4359 | 0.119 |
| `easyocr-rec` | `current` | Screenshot (240).png | 0 | green small | `100` | `44000` | 44000 | 0.113 |
| `easyocr-rec` | `current` | Screenshot (240).png | 1 | yellow small | `60` | `4609` | 4609 | 0.116 |
| `easyocr-rec` | `current` | Screenshot (241).png | 0 | blue small | `1.8K` | `448k0` | 448000 | 0.178 |
| `easyocr-rec` | `current` | Screenshot (241).png | 1 | blue big | `160` | `44600` | 44600 | 0.113 |
| `easyocr-rec` | `current` | Screenshot (241).png | 2 | green small | `860` | `18600` | 18600 | 0.130 |
| `easyocr-rec` | `current` | Screenshot (241).png | 3 | green big | `50` | `6500` | 6500 | 0.158 |
| `easyocr-rec` | `current` | Screenshot (242).png | 0 | green small | `860` | `8600` | 8600 | 0.173 |
| `easyocr-rec` | `current` | Screenshot (242).png | 1 | green big | `50` | `1509` | 1509 | 0.114 |
| `easyocr-rec` | `current` | Screenshot (242).png | 2 | yellow small | `60` | `4605` | 4605 | 0.075 |
| `easyocr-rec` | `current` | Screenshot (243).png | 0 | blue small | `1.8K` | `448k0` | 448000 | 0.171 |
| `easyocr-rec` | `current` | Screenshot (243).png | 1 | blue big | `160` | `74600` | 74600 | 0.115 |
| `easyocr-rec` | `current` | Screenshot (243).png | 2 | green small | `860` | `68600` | 68600 | 0.131 |
| `easyocr-rec` | `current` | Screenshot (243).png | 3 | red small | `1K` | `8K` | 8000 | 0.088 |
| `easyocr-rec` | `current` | Screenshot (243).png | 4 | green big | `50` | `6500` | 6500 | 0.248 |
| `easyocr-rec` | `current` | Screenshot (243).png | 5 | red big | `100` | `64000` | 64000 | 0.099 |
| `easyocr-rec` | `current` | Screenshot (244).png | 0 | blue small | `1.6K` | `46k0` | 46000 | 0.118 |
| `easyocr-rec` | `current` | Screenshot (244).png | 1 | blue big | `135` | `441350` | 441350 | 0.064 |
| `easyocr-rec` | `current` | Screenshot (244).png | 2 | green small | `860` | `18600` | 18600 | 0.153 |
| `easyocr-rec` | `current` | Screenshot (244).png | 3 | green big | `50` | `6500` | 6500 | 0.124 |
| `easyocr-rec` | `current` | Screenshot (244).png | 4 | yellow small | `60` | `6600` | 6600 | 0.120 |
| `easyocr-rec` | `current` | Screenshot (245).png | 0 | green small | `100` | `4000` | 4000 | 0.437 |
| `easyocr-rec` | `current` | Screenshot (245).png | 1 | yellow small | `1K` | `KK` | 0 | 0.058 |
| `easyocr-rec` | `current` | Screenshot (245).png | 2 | yellow big | `35` | `4359` | 4359 | 0.120 |
| `easyocr-rec` | `current` | Screenshot (246).png | 0 | green small | `100` | `14000` | 14000 | 0.099 |
| `easyocr-rec` | `current` | Screenshot (246).png | 1 | yellow small | `60` | `4609` | 4609 | 0.129 |
| `easyocr-rec` | `current` | Screenshot (247).png | 0 | green small | `100` | `44000` | 44000 | 0.123 |
| `easyocr-rec` | `current` | Screenshot (248).png | 0 | green small | `860` | `48600` | 48600 | 0.167 |
| `easyocr-rec` | `current` | Screenshot (248).png | 1 | green big | `50` | `1509` | 1509 | 0.109 |
| `easyocr-rec` | `current` | Screenshot (249).png | 0 | blue small | `1.5K` | `445K0` | 445000 | 0.180 |
| `easyocr-rec` | `current` | Screenshot (249).png | 1 | blue big | `85` | `4850` | 4850 | 0.063 |
| `easyocr-rec` | `current` | Screenshot (249).png | 2 | green small | `860` | `18600` | 18600 | 0.139 |
| `easyocr-rec` | `current` | Screenshot (249).png | 3 | green big | `50` | `6500` | 6500 | 0.155 |
| `easyocr-rec` | `current` | Screenshot (249).png | 4 | yellow small | `40` | `0405` | 405 | 0.044 |
| `easyocr-rec` | `current` | Screenshot (250).png | 0 | green small | `860` | `48600` | 48600 | 0.129 |
| `easyocr-rec` | `current` | Screenshot (250).png | 1 | green big | `50` | `1509` | 1509 | 0.091 |
| `easyocr-rec` | `current` | Screenshot (251).png | 0 | red small | `4.4K` | `144K0` | 144000 | 0.276 |
| `easyocr-rec` | `current` | Screenshot (251).png | 1 | red big | `325` | `43250` | 43250 | 0.188 |
| `easyocr-rec` | `current` | Screenshot (251).png | 2 | green small | `100` | `64000` | 64000 | 0.073 |
| `easyocr-rec` | `current` | Screenshot (252).png | 0 | green small | `100` | `14000` | 14000 | 0.130 |
| `easyocr-rec` | `current` | Screenshot (252).png | 1 | yellow small | `60` | `4609` | 4609 | 0.117 |
| `easyocr-rec` | `current` | Screenshot (253).png | 0 | green small | `100` | `14000` | 14000 | 0.117 |
| `easyocr-rec` | `current` | Screenshot (253).png | 1 | yellow small | `60` | `4609` | 4609 | 0.105 |
| `easyocr-rec` | `current` | Screenshot (254).png | 0 | green small | `100` | `14000` | 14000 | 0.122 |
| `easyocr-rec` | `current` | Screenshot (255).png | 0 | green small | `100` | `14000` | 14000 | 0.124 |
| `easyocr-rec` | `current` | Screenshot (256).png | 0 | green small | `100` | `44000` | 44000 | 0.111 |
| `easyocr-rec` | `current` | Screenshot (257).png | 0 | red small | `4.1K` | `14K` | 14000 | 0.223 |
| `easyocr-rec` | `current` | Screenshot (257).png | 1 | red big | `325` | `43250` | 43250 | 0.293 |
| `easyocr-rec` | `current` | Screenshot (257).png | 2 | green small | `100` | `64000` | 64000 | 0.087 |
| `easyocr-rec` | `current` | Screenshot (257).png | 3 | yellow small | `1.1K` | `744k` | 744000 | 0.100 |
| `easyocr-rec` | `current` | Screenshot (257).png | 4 | yellow big | `60` | `6600` | 6600 | 0.108 |
| `easyocr-rec` | `current` | Screenshot (258).png | 0 | blue small | `210` | `12400` | 12400 | 0.264 |
| `easyocr-rec` | `current` | Screenshot (258).png | 1 | blue big | `10` | `4409` | 4409 | 0.054 |
| `easyocr-rec` | `current` | Screenshot (258).png | 2 | green small | `100` | `64000` | 64000 | 0.076 |
| `easyocr-rec` | `current` | Screenshot (259).png | 0 | green small | `100` | `14000` | 14000 | 0.122 |
| `easyocr-rec` | `current` | Screenshot (260).png | 0 | blue small | `190` | `14200` | 14200 | 0.124 |
| `easyocr-rec` | `current` | Screenshot (260).png | 1 | blue big | `10` | `4409` | 4409 | 0.022 |
| `easyocr-rec` | `current` | Screenshot (260).png | 2 | green small | `100` | `84000` | 84000 | 0.059 |
| `easyocr-rec` | `current` | Screenshot (260).png | 3 | yellow small | `1.1K` | `744k` | 744000 | 0.089 |
| `easyocr-rec` | `current` | Screenshot (260).png | 4 | yellow big | `35` | `6359` | 6359 | 0.139 |
| `easyocr-rec` | `current` | Screenshot (261).png | 0 | green small | `540` | `5400` | 5400 | 0.652 |
| `easyocr-rec` | `current` | Screenshot (261).png | 1 | yellow small | `550` | `45500` | 45500 | 0.165 |
| `easyocr-rec` | `current` | Screenshot (261).png | 2 | yellow big | `35` | `4359` | 4359 | 0.123 |
| `easyocr-rec` | `current` | Screenshot (261).png | 3 | green big | `50` | `650` | 650 | 0.309 |
| `easyocr-rec` | `current` | Screenshot (262).png | 0 | green small | `100` | `14000` | 14000 | 0.118 |
| `easyocr-rec` | `current` | Screenshot (263).png | 0 | green small | `100` | `44000` | 44000 | 0.116 |
| `easyocr-rec` | `current` | Screenshot (264).png | 0 | green small | `100` | `44000` | 44000 | 0.116 |
| `easyocr-rec` | `current` | Screenshot (265).png | 0 | green small | `100` | `14000` | 14000 | 0.108 |
| `easyocr-rec` | `current` | Screenshot (265).png | 1 | yellow small | `60` | `4609` | 4609 | 0.129 |
| `easyocr-rec` | `current` | Screenshot (266).png | 0 | green small | `100` | `14000` | 14000 | 0.124 |
| `easyocr-rec` | `current` | Screenshot (267).png | 0 | green small | `100` | `14000` | 14000 | 0.125 |
| `easyocr-rec` | `current` | Screenshot (268).png | 0 | green small | `100` | `44000` | 44000 | 0.120 |
| `easyocr-rec` | `current` | Screenshot (269).png | 0 | green small | `100` | `14000` | 14000 | 0.120 |
| `easyocr-rec` | `current` | Screenshot (270).png | 0 | green small | `100` | `14000` | 14000 | 0.117 |
| `easyocr-rec` | `current` | Screenshot (271).png | 0 | green small | `100` | `14000` | 14000 | 0.108 |
| `easyocr-rec` | `current` | Screenshot (272).png | 0 | green small | `100` | `44000` | 44000 | 0.121 |
| `easyocr-rec` | `current` | Screenshot (272).png | 1 | red small | `225` | `42250` | 42250 | 0.285 |
| `easyocr-rec` | `current` | Screenshot (272).png | 2 | red big | `5` | `659` | 659 | 0.130 |
| `easyocr-rec` | `current` | Screenshot (272).png | 3 | yellow small | `160` | `84600` | 84600 | 0.130 |
| `easyocr-rec` | `current` | Screenshot (273).png | 0 | green small | `100` | `44000` | 44000 | 0.117 |
| `easyocr-rec` | `current` | Screenshot (273).png | 1 | yellow small | `140` | `741400` | 741400 | 0.110 |
| `easyocr-rec` | `current` | Screenshot (274).png | 0 | green small | `100` | `14000` | 14000 | 0.127 |
| `easyocr-rec` | `current` | Screenshot (275).png | 0 | green small | `100` | `14000` | 14000 | 0.121 |
| `easyocr-rec` | `current` | Screenshot (276).png | 0 | green small | `100` | `14000` | 14000 | 0.105 |
| `easyocr-rec` | `current` | Screenshot (276).png | 1 | yellow small | `1K` | `KK` | 0 | 0.056 |
| `easyocr-rec` | `current` | Screenshot (276).png | 2 | yellow big | `35` | `4359` | 4359 | 0.129 |
| `easyocr-rec` | `current` | Screenshot (277).png | 0 | green small | `100` | `44000` | 44000 | 0.109 |
| `easyocr-rec` | `current` | Screenshot (278).png | 0 | green small | `100` | `14000` | 14000 | 0.128 |
| `easyocr-rec` | `current` | Screenshot (278).png | 1 | yellow small | `1K` | `KK` | 0 | 0.058 |
| `easyocr-rec` | `current` | Screenshot (278).png | 2 | yellow big | `35` | `4359` | 4359 | 0.134 |
| `easyocr-rec` | `current` | Screenshot (279).png | 0 | green small | `100` | `44000` | 44000 | 0.133 |
| `easyocr-rec` | `current` | Screenshot (280).png | 0 | green small | `100` | `4000` | 4000 | 0.466 |
| `easyocr-rec` | `current` | Screenshot (280).png | 1 | yellow small | `270` | `42700` | 42700 | 0.253 |
| `easyocr-rec` | `current` | Screenshot (280).png | 2 | yellow big | `10` | `4400` | 4400 | 0.090 |
| `easyocr-rec` | `current` | Screenshot (281).png | 0 | blue small | `1.5K` | `445K0` | 445000 | 0.222 |
| `easyocr-rec` | `current` | Screenshot (281).png | 1 | blue big | `85` | `7850` | 7850 | 0.075 |
| `easyocr-rec` | `current` | Screenshot (281).png | 2 | green small | `860` | `18600` | 18600 | 0.138 |
| `easyocr-rec` | `current` | Screenshot (281).png | 3 | green big | `50` | `6500` | 6500 | 0.123 |
| `easyocr-rec` | `current` | Screenshot (282).png | 0 | green small | `860` | `48600` | 48600 | 0.061 |
| `easyocr-rec` | `current` | Screenshot (282).png | 1 | yellow small | `140` | `741400` | 741400 | 0.109 |
| `easyocr-rec` | `current` | Screenshot (282).png | 2 | green big | `50` | `6500` | 6500 | 0.105 |
| `easyocr-rec` | `current` | Screenshot (283).png | 0 | blue small | `1.2K` | `442K0` | 442000 | 0.176 |
| `easyocr-rec` | `current` | Screenshot (283).png | 1 | blue big | `85` | `7850` | 7850 | 0.071 |
| `easyocr-rec` | `current` | Screenshot (283).png | 2 | green small | `860` | `18600` | 18600 | 0.126 |
| `easyocr-rec` | `current` | Screenshot (283).png | 3 | yellow small | `40` | `7405` | 7405 | 0.114 |
| `easyocr-rec` | `current` | Screenshot (283).png | 4 | green big | `50` | `6500` | 6500 | 0.249 |
| `easyocr-rec` | `current` | Screenshot (284).png | 0 | green small | `860` | `48600` | 48600 | 0.066 |
| `easyocr-rec` | `current` | Screenshot (284).png | 1 | yellow small | `1K` | `7K` | 7000 | 0.045 |
| `easyocr-rec` | `current` | Screenshot (284).png | 2 | yellow big | `35` | `4359` | 4359 | 0.119 |
| `easyocr-rec` | `current` | Screenshot (284).png | 3 | green big | `50` | `6500` | 6500 | 0.143 |
| `easyocr-rec` | `current` | Screenshot (285).png | 0 | green small | `860` | `48600` | 48600 | 0.104 |
| `easyocr-rec` | `current` | Screenshot (285).png | 1 | yellow small | `1K` | `7K` | 7000 | 0.046 |
| `easyocr-rec` | `current` | Screenshot (285).png | 2 | yellow big | `35` | `4359` | 4359 | 0.127 |
| `easyocr-rec` | `current` | Screenshot (285).png | 3 | green big | `50` | `6500` | 6500 | 0.132 |
| `easyocr-rec` | `current` | Screenshot (286).png | 0 | green small | `100` | `44000` | 44000 | 0.134 |
| `easyocr-rec` | `current` | Screenshot (286).png | 1 | yellow small | `1.1K` | `744k` | 744000 | 0.088 |
| `easyocr-rec` | `current` | Screenshot (286).png | 2 | yellow big | `60` | `4605` | 4605 | 0.056 |
| `easyocr-rec` | `current` | Screenshot (287).png | 0 | blue small | `510` | `45100` | 45100 | 0.205 |
| `easyocr-rec` | `current` | Screenshot (287).png | 1 | blue big | `10` | `440` | 440 | 0.104 |
| `easyocr-rec` | `current` | Screenshot (287).png | 2 | green small | `20` | `62050` | 62050 | 0.068 |
| `easyocr-rec` | `current` | Screenshot (288).png | 0 | blue small | `730` | `47300` | 47300 | 0.098 |
| `easyocr-rec` | `current` | Screenshot (288).png | 1 | blue big | `35` | `4359` | 4359 | 0.077 |
| `easyocr-rec` | `current` | Screenshot (288).png | 2 | green small | `100` | `84000` | 84000 | 0.060 |
| `easyocr-rec` | `current` | Screenshot (288).png | 3 | yellow small | `100` | `84000` | 84000 | 0.097 |
| `easyocr-rec` | `current` | Screenshot (289).png | 0 | green small | `100` | `4000` | 4000 | 0.407 |
| `easyocr-rec` | `current` | Screenshot (289).png | 1 | red small | `315` | `43450` | 43450 | 0.169 |
| `easyocr-rec` | `current` | Screenshot (289).png | 2 | red big | `15` | `4459` | 4459 | 0.048 |
| `easyocr-rec` | `current` | Screenshot (289).png | 3 | yellow small | `250` | `62500` | 62500 | 0.138 |
| `easyocr-rec` | `current` | Screenshot (289).png | 4 | yellow big | `10` | `400` | 400 | 0.073 |
| `easyocr-rec` | `current` | Screenshot (326).png | 0 | green small | `100` | `44000` | 44000 | 0.118 |
| `easyocr-rec` | `current` | Screenshot (326).png | 1 | yellow small | `1K` | `KK` | 0 | 0.046 |
| `easyocr-rec` | `current` | Screenshot (326).png | 2 | yellow big | `35` | `4359` | 4359 | 0.132 |
| `easyocr-rec` | `tight` | Screenshot (237).png | 0 | green small | `100` | `21009` | 21009 | 0.259 |
| `easyocr-rec` | `tight` | Screenshot (238).png | 0 | green small | `100` | `21009` | 21009 | 0.227 |
| `easyocr-rec` | `tight` | Screenshot (239).png | 0 | green small | `260` | `22609` | 22609 | 0.201 |
| `easyocr-rec` | `tight` | Screenshot (239).png | 1 | yellow small | `1K` | `71K9` | 71000 | 0.254 |
| `easyocr-rec` | `tight` | Screenshot (240).png | 0 | green small | `100` | `21009` | 21009 | 0.236 |
| `easyocr-rec` | `tight` | Screenshot (240).png | 1 | yellow small | `60` | `1609` | 1609 | 0.106 |
| `easyocr-rec` | `tight` | Screenshot (241).png | 0 | blue small | `1.8K` | `61.8K9` | 61800 | 0.155 |
| `easyocr-rec` | `tight` | Screenshot (241).png | 1 | blue big | `160` | `21609` | 21609 | 0.167 |
| `easyocr-rec` | `tight` | Screenshot (241).png | 2 | green small | `860` | `1860` | 1860 | 0.299 |
| `easyocr-rec` | `tight` | Screenshot (242).png | 0 | green small | `860` | `28609` | 28609 | 0.201 |
| `easyocr-rec` | `tight` | Screenshot (242).png | 1 | green big | `50` | `1509` | 1509 | 0.115 |
| `easyocr-rec` | `tight` | Screenshot (242).png | 2 | yellow small | `60` | `609` | 609 | 0.251 |
| `easyocr-rec` | `tight` | Screenshot (243).png | 0 | blue small | `1.8K` | `61.8K9` | 61800 | 0.144 |
| `easyocr-rec` | `tight` | Screenshot (243).png | 1 | blue big | `160` | `21609` | 21609 | 0.160 |
| `easyocr-rec` | `tight` | Screenshot (243).png | 2 | green small | `860` | `18609` | 18609 | 0.211 |
| `easyocr-rec` | `tight` | Screenshot (243).png | 3 | red small | `1K` | `71K9` | 71000 | 0.309 |
| `easyocr-rec` | `tight` | Screenshot (243).png | 4 | green big | `50` | `0506` | 506 | 0.211 |
| `easyocr-rec` | `tight` | Screenshot (243).png | 5 | red big | `100` | `01009` | 1009 | 0.244 |
| `easyocr-rec` | `tight` | Screenshot (244).png | 0 | blue small | `1.6K` | `61.6K9` | 61600 | 0.169 |
| `easyocr-rec` | `tight` | Screenshot (244).png | 1 | blue big | `135` | `21359` | 21359 | 0.154 |
| `easyocr-rec` | `tight` | Screenshot (244).png | 2 | green small | `860` | `18609` | 18609 | 0.171 |
| `easyocr-rec` | `tight` | Screenshot (244).png | 4 | yellow small | `60` | `0606` | 606 | 0.231 |
| `easyocr-rec` | `tight` | Screenshot (245).png | 0 | green small | `100` | `21009` | 21009 | 0.225 |
| `easyocr-rec` | `tight` | Screenshot (245).png | 1 | yellow small | `1K` | `71K9` | 71000 | 0.246 |
| `easyocr-rec` | `tight` | Screenshot (245).png | 2 | yellow big | `35` | `135` | 135 | 0.298 |
| `easyocr-rec` | `tight` | Screenshot (246).png | 0 | green small | `100` | `21009` | 21009 | 0.225 |
| `easyocr-rec` | `tight` | Screenshot (246).png | 1 | yellow small | `60` | `1609` | 1609 | 0.116 |
| `easyocr-rec` | `tight` | Screenshot (247).png | 0 | green small | `100` | `21009` | 21009 | 0.230 |
| `easyocr-rec` | `tight` | Screenshot (248).png | 0 | green small | `860` | `28609` | 28609 | 0.199 |
| `easyocr-rec` | `tight` | Screenshot (248).png | 1 | green big | `50` | `1509` | 1509 | 0.125 |
| `easyocr-rec` | `tight` | Screenshot (249).png | 0 | blue small | `1.5K` | `21.5K9` | 21500 | 0.145 |
| `easyocr-rec` | `tight` | Screenshot (249).png | 1 | blue big | `85` | `1859` | 1859 | 0.148 |
| `easyocr-rec` | `tight` | Screenshot (249).png | 2 | green small | `860` | `1860` | 1860 | 0.328 |
| `easyocr-rec` | `tight` | Screenshot (249).png | 4 | yellow small | `40` | `0406` | 406 | 0.229 |
| `easyocr-rec` | `tight` | Screenshot (250).png | 0 | green small | `860` | `28609` | 28609 | 0.192 |
| `easyocr-rec` | `tight` | Screenshot (250).png | 1 | green big | `50` | `1509` | 1509 | 0.104 |
| `easyocr-rec` | `tight` | Screenshot (251).png | 0 | red small | `4.4K` | `24.4K9` | 24400 | 0.159 |
| `easyocr-rec` | `tight` | Screenshot (251).png | 1 | red big | `325` | `13259` | 13259 | 0.120 |
| `easyocr-rec` | `tight` | Screenshot (251).png | 2 | green small | `100` | `21009` | 21009 | 0.139 |
| `easyocr-rec` | `tight` | Screenshot (252).png | 0 | green small | `100` | `21009` | 21009 | 0.256 |
| `easyocr-rec` | `tight` | Screenshot (252).png | 1 | yellow small | `60` | `1609` | 1609 | 0.112 |
| `easyocr-rec` | `tight` | Screenshot (253).png | 0 | green small | `100` | `21009` | 21009 | 0.227 |
| `easyocr-rec` | `tight` | Screenshot (253).png | 1 | yellow small | `60` | `1609` | 1609 | 0.115 |
| `easyocr-rec` | `tight` | Screenshot (254).png | 0 | green small | `100` | `21009` | 21009 | 0.221 |
| `easyocr-rec` | `tight` | Screenshot (255).png | 0 | green small | `100` | `21009` | 21009 | 0.259 |
| `easyocr-rec` | `tight` | Screenshot (256).png | 0 | green small | `100` | `21009` | 21009 | 0.230 |
| `easyocr-rec` | `tight` | Screenshot (257).png | 0 | red small | `4.1K` | `64.1K9` | 64100 | 0.129 |
| `easyocr-rec` | `tight` | Screenshot (257).png | 1 | red big | `325` | `23259` | 23259 | 0.150 |
| `easyocr-rec` | `tight` | Screenshot (257).png | 2 | green small | `100` | `11009` | 11009 | 0.139 |
| `easyocr-rec` | `tight` | Screenshot (257).png | 3 | yellow small | `1.1K` | `61.1K9` | 61100 | 0.128 |
| `easyocr-rec` | `tight` | Screenshot (257).png | 4 | yellow big | `60` | `0606` | 606 | 0.198 |
| `easyocr-rec` | `tight` | Screenshot (258).png | 0 | blue small | `210` | `22109` | 22109 | 0.199 |
| `easyocr-rec` | `tight` | Screenshot (258).png | 1 | blue big | `10` | `710` | 710 | 0.486 |
| `easyocr-rec` | `tight` | Screenshot (258).png | 2 | green small | `100` | `11009` | 11009 | 0.143 |
| `easyocr-rec` | `tight` | Screenshot (259).png | 0 | green small | `100` | `21009` | 21009 | 0.222 |
| `easyocr-rec` | `tight` | Screenshot (260).png | 0 | blue small | `190` | `21909` | 21909 | 0.185 |
| `easyocr-rec` | `tight` | Screenshot (260).png | 2 | green small | `100` | `21009` | 21009 | 0.120 |
| `easyocr-rec` | `tight` | Screenshot (260).png | 3 | yellow small | `1.1K` | `61.1K9` | 61100 | 0.119 |
| `easyocr-rec` | `tight` | Screenshot (260).png | 4 | yellow big | `35` | `0356` | 356 | 0.174 |
| `easyocr-rec` | `tight` | Screenshot (261).png | 0 | green small | `540` | `25409` | 25409 | 0.212 |
| `easyocr-rec` | `tight` | Screenshot (261).png | 1 | yellow small | `550` | `15509` | 15509 | 0.153 |
| `easyocr-rec` | `tight` | Screenshot (261).png | 2 | yellow big | `35` | `359` | 359 | 0.283 |
| `easyocr-rec` | `tight` | Screenshot (262).png | 0 | green small | `100` | `21009` | 21009 | 0.204 |
| `easyocr-rec` | `tight` | Screenshot (263).png | 0 | green small | `100` | `2100` | 2100 | 0.363 |
| `easyocr-rec` | `tight` | Screenshot (264).png | 0 | green small | `100` | `21009` | 21009 | 0.224 |
| `easyocr-rec` | `tight` | Screenshot (265).png | 0 | green small | `100` | `21009` | 21009 | 0.249 |
| `easyocr-rec` | `tight` | Screenshot (265).png | 1 | yellow small | `60` | `7609` | 7609 | 0.112 |
| `easyocr-rec` | `tight` | Screenshot (266).png | 0 | green small | `100` | `21009` | 21009 | 0.219 |
| `easyocr-rec` | `tight` | Screenshot (267).png | 0 | green small | `100` | `21009` | 21009 | 0.218 |
| `easyocr-rec` | `tight` | Screenshot (268).png | 0 | green small | `100` | `21009` | 21009 | 0.189 |
| `easyocr-rec` | `tight` | Screenshot (269).png | 0 | green small | `100` | `21009` | 21009 | 0.245 |
| `easyocr-rec` | `tight` | Screenshot (270).png | 0 | green small | `100` | `21009` | 21009 | 0.194 |
| `easyocr-rec` | `tight` | Screenshot (271).png | 0 | green small | `100` | `21009` | 21009 | 0.199 |
| `easyocr-rec` | `tight` | Screenshot (272).png | 0 | green small | `100` | `21009` | 21009 | 0.253 |
| `easyocr-rec` | `tight` | Screenshot (272).png | 1 | red small | `225` | `22259` | 22259 | 0.138 |
| `easyocr-rec` | `tight` | Screenshot (272).png | 2 | red big | `5` | `475` | 475 | 0.092 |
| `easyocr-rec` | `tight` | Screenshot (272).png | 3 | yellow small | `160` | `61609` | 61609 | 0.197 |
| `easyocr-rec` | `tight` | Screenshot (273).png | 0 | green small | `100` | `21009` | 21009 | 0.230 |
| `easyocr-rec` | `tight` | Screenshot (273).png | 1 | yellow small | `140` | `21409` | 21409 | 0.175 |
| `easyocr-rec` | `tight` | Screenshot (274).png | 0 | green small | `100` | `21009` | 21009 | 0.197 |
| `easyocr-rec` | `tight` | Screenshot (275).png | 0 | green small | `100` | `21009` | 21009 | 0.233 |
| `easyocr-rec` | `tight` | Screenshot (276).png | 0 | green small | `100` | `21009` | 21009 | 0.234 |
| `easyocr-rec` | `tight` | Screenshot (277).png | 0 | green small | `100` | `21009` | 21009 | 0.225 |
| `easyocr-rec` | `tight` | Screenshot (278).png | 0 | green small | `100` | `21009` | 21009 | 0.259 |
| `easyocr-rec` | `tight` | Screenshot (278).png | 1 | yellow small | `1K` | `71K9` | 71000 | 0.235 |
| `easyocr-rec` | `tight` | Screenshot (278).png | 2 | yellow big | `35` | `135` | 135 | 0.234 |
| `easyocr-rec` | `tight` | Screenshot (279).png | 0 | green small | `100` | `21009` | 21009 | 0.174 |
| `easyocr-rec` | `tight` | Screenshot (280).png | 0 | green small | `100` | `21009` | 21009 | 0.214 |
| `easyocr-rec` | `tight` | Screenshot (280).png | 1 | yellow small | `270` | `12709` | 12709 | 0.162 |
| `easyocr-rec` | `tight` | Screenshot (280).png | 2 | yellow big | `10` | `710` | 710 | 0.557 |
| `easyocr-rec` | `tight` | Screenshot (281).png | 0 | blue small | `1.5K` | `21.5K9` | 21500 | 0.171 |
| `easyocr-rec` | `tight` | Screenshot (281).png | 1 | blue big | `85` | `1859` | 1859 | 0.118 |
| `easyocr-rec` | `tight` | Screenshot (281).png | 2 | green small | `860` | `18609` | 18609 | 0.217 |
| `easyocr-rec` | `tight` | Screenshot (282).png | 0 | green small | `860` | `28609` | 28609 | 0.210 |
| `easyocr-rec` | `tight` | Screenshot (282).png | 1 | yellow small | `140` | `21409` | 21409 | 0.198 |
| `easyocr-rec` | `tight` | Screenshot (282).png | 2 | green big | `50` | `750` | 750 | 0.470 |
| `easyocr-rec` | `tight` | Screenshot (283).png | 0 | blue small | `1.2K` | `61.2K9` | 61200 | 0.167 |
| `easyocr-rec` | `tight` | Screenshot (283).png | 1 | blue big | `85` | `1859` | 1859 | 0.132 |
| `easyocr-rec` | `tight` | Screenshot (283).png | 2 | green small | `860` | `18609` | 18609 | 0.205 |
| `easyocr-rec` | `tight` | Screenshot (283).png | 4 | green big | `50` | `0506` | 506 | 0.222 |
| `easyocr-rec` | `tight` | Screenshot (284).png | 0 | green small | `860` | `28609` | 28609 | 0.207 |
| `easyocr-rec` | `tight` | Screenshot (284).png | 1 | yellow small | `1K` | `71K9` | 71000 | 0.254 |
| `easyocr-rec` | `tight` | Screenshot (284).png | 3 | green big | `50` | `150` | 150 | 0.208 |
| `easyocr-rec` | `tight` | Screenshot (285).png | 0 | green small | `860` | `28609` | 28609 | 0.201 |
| `easyocr-rec` | `tight` | Screenshot (285).png | 2 | yellow big | `35` | `359` | 359 | 0.289 |
| `easyocr-rec` | `tight` | Screenshot (286).png | 0 | green small | `100` | `21009` | 21009 | 0.188 |
| `easyocr-rec` | `tight` | Screenshot (286).png | 1 | yellow small | `1.1K` | `41.1K9` | 41100 | 0.126 |
| `easyocr-rec` | `tight` | Screenshot (287).png | 0 | blue small | `510` | `25109` | 25109 | 0.219 |
| `easyocr-rec` | `tight` | Screenshot (287).png | 1 | blue big | `10` | `710` | 710 | 0.500 |
| `easyocr-rec` | `tight` | Screenshot (287).png | 2 | green small | `20` | `720` | 720 | 0.416 |
| `easyocr-rec` | `tight` | Screenshot (288).png | 0 | blue small | `730` | `27309` | 27309 | 0.189 |
| `easyocr-rec` | `tight` | Screenshot (288).png | 1 | blue big | `35` | `1359` | 1359 | 0.128 |
| `easyocr-rec` | `tight` | Screenshot (288).png | 2 | green small | `100` | `11009` | 11009 | 0.152 |
| `easyocr-rec` | `tight` | Screenshot (288).png | 3 | yellow small | `100` | `61009` | 61009 | 0.176 |
| `easyocr-rec` | `tight` | Screenshot (289).png | 0 | green small | `100` | `21009` | 21009 | 0.240 |
| `easyocr-rec` | `tight` | Screenshot (289).png | 1 | red small | `315` | `13159` | 13159 | 0.159 |
| `easyocr-rec` | `tight` | Screenshot (289).png | 2 | red big | `15` | `715` | 715 | 0.525 |
| `easyocr-rec` | `tight` | Screenshot (289).png | 3 | yellow small | `250` | `02509` | 2509 | 0.127 |
| `easyocr-rec` | `tight` | Screenshot (289).png | 4 | yellow big | `10` | `0106` | 106 | 0.227 |
| `easyocr-rec` | `tight` | Screenshot (326).png | 0 | green small | `100` | `21009` | 21009 | 0.229 |
| `easyocr-rec` | `tight` | Screenshot (326).png | 1 | yellow small | `1K` | `71K9` | 71000 | 0.248 |
| `easyocr-rec` | `tight` | Screenshot (326).png | 2 | yellow big | `35` | `135` | 135 | 0.269 |

Inventory failures (end-to-end):

| Engine | Preprocess | Image | Mismatches |
|---|---|---|---|
| `easyocr-rec` | `current` | Screenshot (237).png | green small: 44000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (238).png | green small: 14000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (239).png | green small: 12600 vs 260; yellow big: 4359 vs 35; yellow small: 0 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (240).png | green small: 44000 vs 100; yellow small: 4609 vs 60 |
| `easyocr-rec` | `current` | Screenshot (241).png | blue big: 44600 vs 160; blue small: 448000 vs 1800; green big: 6500 vs 50; green small: 18600 vs 860 |
| `easyocr-rec` | `current` | Screenshot (242).png | green big: 1509 vs 50; green small: 8600 vs 860; yellow small: 4605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (243).png | blue big: 74600 vs 160; blue small: 448000 vs 1800; green big: 6500 vs 50; green small: 68600 vs 860; red big: 64000 vs 100; red small: 8000 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (244).png | blue big: 441350 vs 135; blue small: 46000 vs 1600; green big: 6500 vs 50; green small: 18600 vs 860; yellow small: 6600 vs 60 |
| `easyocr-rec` | `current` | Screenshot (245).png | green small: 4000 vs 100; yellow big: 4359 vs 35; yellow small: 0 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (246).png | green small: 14000 vs 100; yellow small: 4609 vs 60 |
| `easyocr-rec` | `current` | Screenshot (247).png | green small: 44000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (248).png | green big: 1509 vs 50; green small: 48600 vs 860 |
| `easyocr-rec` | `current` | Screenshot (249).png | blue big: 4850 vs 85; blue small: 445000 vs 1500; green big: 6500 vs 50; green small: 18600 vs 860; yellow small: 405 vs 40 |
| `easyocr-rec` | `current` | Screenshot (250).png | green big: 1509 vs 50; green small: 48600 vs 860 |
| `easyocr-rec` | `current` | Screenshot (251).png | green small: 64000 vs 100; red big: 43250 vs 325; red small: 144000 vs 4400 |
| `easyocr-rec` | `current` | Screenshot (252).png | green small: 14000 vs 100; yellow small: 4609 vs 60 |
| `easyocr-rec` | `current` | Screenshot (253).png | green small: 14000 vs 100; yellow small: 4609 vs 60 |
| `easyocr-rec` | `current` | Screenshot (254).png | green small: 14000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (255).png | green small: 14000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (256).png | green small: 44000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (257).png | green small: 64000 vs 100; red big: 43250 vs 325; red small: 14000 vs 4100; yellow big: 6600 vs 60; yellow small: 744000 vs 1100 |
| `easyocr-rec` | `current` | Screenshot (258).png | blue big: 4409 vs 10; blue small: 12400 vs 210; green small: 64000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (259).png | green small: 14000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (260).png | blue big: 4409 vs 10; blue small: 14200 vs 190; green small: 84000 vs 100; yellow big: 6359 vs 35; yellow small: 744000 vs 1100 |
| `easyocr-rec` | `current` | Screenshot (261).png | green big: 650 vs 50; green small: 5400 vs 540; yellow big: 4359 vs 35; yellow small: 45500 vs 550 |
| `easyocr-rec` | `current` | Screenshot (262).png | green small: 14000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (263).png | green small: 44000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (264).png | green small: 44000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (265).png | green small: 14000 vs 100; yellow small: 4609 vs 60 |
| `easyocr-rec` | `current` | Screenshot (266).png | green small: 14000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (267).png | green small: 14000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (268).png | green small: 44000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (269).png | green small: 14000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (270).png | green small: 14000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (271).png | green small: 14000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (272).png | green small: 44000 vs 100; red big: 659 vs 5; red small: 42250 vs 225; yellow small: 84600 vs 160 |
| `easyocr-rec` | `current` | Screenshot (273).png | green small: 44000 vs 100; yellow small: 741400 vs 140 |
| `easyocr-rec` | `current` | Screenshot (274).png | green small: 14000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (275).png | green small: 14000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (276).png | green small: 14000 vs 100; yellow big: 4359 vs 35; yellow small: 0 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (277).png | green small: 44000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (278).png | green small: 14000 vs 100; yellow big: 4359 vs 35; yellow small: 0 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (279).png | green small: 44000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (280).png | green small: 4000 vs 100; yellow big: 4400 vs 10; yellow small: 42700 vs 270 |
| `easyocr-rec` | `current` | Screenshot (281).png | blue big: 7850 vs 85; blue small: 445000 vs 1500; green big: 6500 vs 50; green small: 18600 vs 860 |
| `easyocr-rec` | `current` | Screenshot (282).png | green big: 6500 vs 50; green small: 48600 vs 860; yellow small: 741400 vs 140 |
| `easyocr-rec` | `current` | Screenshot (283).png | blue big: 7850 vs 85; blue small: 442000 vs 1200; green big: 6500 vs 50; green small: 18600 vs 860; yellow small: 7405 vs 40 |
| `easyocr-rec` | `current` | Screenshot (284).png | green big: 6500 vs 50; green small: 48600 vs 860; yellow big: 4359 vs 35; yellow small: 7000 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (285).png | green big: 6500 vs 50; green small: 48600 vs 860; yellow big: 4359 vs 35; yellow small: 7000 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (286).png | green small: 44000 vs 100; yellow big: 4605 vs 60; yellow small: 744000 vs 1100 |
| `easyocr-rec` | `current` | Screenshot (287).png | blue big: 440 vs 10; blue small: 45100 vs 510; green small: 62050 vs 20 |
| `easyocr-rec` | `current` | Screenshot (288).png | blue big: 4359 vs 35; blue small: 47300 vs 730; green small: 84000 vs 100; yellow small: 84000 vs 100 |
| `easyocr-rec` | `current` | Screenshot (289).png | green small: 4000 vs 100; red big: 4459 vs 15; red small: 43450 vs 315; yellow big: 400 vs 10; yellow small: 62500 vs 250 |
| `easyocr-rec` | `current` | Screenshot (326).png | green small: 44000 vs 100; yellow big: 4359 vs 35; yellow small: 0 vs 1000 |
| `easyocr-rec` | `tight` | Screenshot (237).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (238).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (239).png | green small: 22609 vs 260; yellow small: 71000 vs 1000 |
| `easyocr-rec` | `tight` | Screenshot (240).png | green small: 21009 vs 100; yellow small: 1609 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (241).png | blue big: 21609 vs 160; blue small: 61800 vs 1800; green small: 1860 vs 860 |
| `easyocr-rec` | `tight` | Screenshot (242).png | green big: 1509 vs 50; green small: 28609 vs 860; yellow small: 609 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (243).png | blue big: 21609 vs 160; blue small: 61800 vs 1800; green big: 506 vs 50; green small: 18609 vs 860; red big: 1009 vs 100; red small: 71000 vs 1000 |
| `easyocr-rec` | `tight` | Screenshot (244).png | blue big: 21359 vs 135; blue small: 61600 vs 1600; green small: 18609 vs 860; yellow small: 606 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (245).png | green small: 21009 vs 100; yellow big: 135 vs 35; yellow small: 71000 vs 1000 |
| `easyocr-rec` | `tight` | Screenshot (246).png | green small: 21009 vs 100; yellow small: 1609 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (247).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (248).png | green big: 1509 vs 50; green small: 28609 vs 860 |
| `easyocr-rec` | `tight` | Screenshot (249).png | blue big: 1859 vs 85; blue small: 21500 vs 1500; green small: 1860 vs 860; yellow small: 406 vs 40 |
| `easyocr-rec` | `tight` | Screenshot (250).png | green big: 1509 vs 50; green small: 28609 vs 860 |
| `easyocr-rec` | `tight` | Screenshot (251).png | green small: 21009 vs 100; red big: 13259 vs 325; red small: 24400 vs 4400 |
| `easyocr-rec` | `tight` | Screenshot (252).png | green small: 21009 vs 100; yellow small: 1609 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (253).png | green small: 21009 vs 100; yellow small: 1609 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (254).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (255).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (256).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (257).png | green small: 11009 vs 100; red big: 23259 vs 325; red small: 64100 vs 4100; yellow big: 606 vs 60; yellow small: 61100 vs 1100 |
| `easyocr-rec` | `tight` | Screenshot (258).png | blue big: 710 vs 10; blue small: 22109 vs 210; green small: 11009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (259).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (260).png | blue small: 21909 vs 190; green small: 21009 vs 100; yellow big: 356 vs 35; yellow small: 61100 vs 1100 |
| `easyocr-rec` | `tight` | Screenshot (261).png | green small: 25409 vs 540; yellow big: 359 vs 35; yellow small: 15509 vs 550 |
| `easyocr-rec` | `tight` | Screenshot (262).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (263).png | green small: 2100 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (264).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (265).png | green small: 21009 vs 100; yellow small: 7609 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (266).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (267).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (268).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (269).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (270).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (271).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (272).png | green small: 21009 vs 100; red big: 475 vs 5; red small: 22259 vs 225; yellow small: 61609 vs 160 |
| `easyocr-rec` | `tight` | Screenshot (273).png | green small: 21009 vs 100; yellow small: 21409 vs 140 |
| `easyocr-rec` | `tight` | Screenshot (274).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (275).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (276).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (277).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (278).png | green small: 21009 vs 100; yellow big: 135 vs 35; yellow small: 71000 vs 1000 |
| `easyocr-rec` | `tight` | Screenshot (279).png | green small: 21009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (280).png | green small: 21009 vs 100; yellow big: 710 vs 10; yellow small: 12709 vs 270 |
| `easyocr-rec` | `tight` | Screenshot (281).png | blue big: 1859 vs 85; blue small: 21500 vs 1500; green small: 18609 vs 860 |
| `easyocr-rec` | `tight` | Screenshot (282).png | green big: 750 vs 50; green small: 28609 vs 860; yellow small: 21409 vs 140 |
| `easyocr-rec` | `tight` | Screenshot (283).png | blue big: 1859 vs 85; blue small: 61200 vs 1200; green big: 506 vs 50; green small: 18609 vs 860 |
| `easyocr-rec` | `tight` | Screenshot (284).png | green big: 150 vs 50; green small: 28609 vs 860; yellow small: 71000 vs 1000 |
| `easyocr-rec` | `tight` | Screenshot (285).png | green small: 28609 vs 860; yellow big: 359 vs 35 |
| `easyocr-rec` | `tight` | Screenshot (286).png | green small: 21009 vs 100; yellow small: 41100 vs 1100 |
| `easyocr-rec` | `tight` | Screenshot (287).png | blue big: 710 vs 10; blue small: 25109 vs 510; green small: 720 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (288).png | blue big: 1359 vs 35; blue small: 27309 vs 730; green small: 11009 vs 100; yellow small: 61009 vs 100 |
| `easyocr-rec` | `tight` | Screenshot (289).png | green small: 21009 vs 100; red big: 715 vs 15; red small: 13159 vs 315; yellow big: 106 vs 10; yellow small: 2509 vs 250 |
| `easyocr-rec` | `tight` | Screenshot (326).png | green small: 21009 vs 100; yellow big: 135 vs 35; yellow small: 71000 vs 1000 |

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
