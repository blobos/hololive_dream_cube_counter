# OCR engine matrix

> **CPU only.** Every timing below comes from CPU inference: this machine has no usable CUDA device (`torch.cuda.is_available()` is False; torch is a CUDA 13 build, the driver reports 12.4).

> Timings are wall-clock and machine-load dependent, and models are loaded once for the whole matrix, so a cell run here is usually faster than the same cell run on its own in a fresh process. Compare accuracy across cells; read seconds as rough cost, not a fixed benchmark.

- Images: `experiments/experiment_files/color_experiment_inputs/yellow_filter`
- Gem ground truth: `experiments/experiment_files/color_experiment_labels/yellow_filter_ground_truth.json`
- Slot ground truth: not used (inventory-level scoring only)
- Crop mode: `fixed`; row-aware: False
- Color normalization: `pill-neutral`

## End-to-end inventory accuracy and cost

| Engine | Preprocess | Exact images | Mismatched labels | Absolute error | Wall seconds | CPU seconds | Avg CPU core use | s/image |
|---|---|---|---|---|---|---|---|---|
| `easyocr-rec` | `current` | 0/54 | 126 | 3143461 | 2.85 | 29.5 | 1033.5% | 0.0528 |
| `easyocr-rec` | `tight` | 0/54 | 126 | 667225 | 2.75 | 28.6 | 1041.2% | 0.0509 |
| `rapidocr-rec` | `current` | 54/54 | 0 | 0 | 2.68 | 57.2 | 2133.4% | 0.0496 |
| `rapidocr-rec` | `tight` | 54/54 | 0 | 0 | 2.32 | 55.6 | 2400.6% | 0.0429 |

## Per-engine aggregate across preprocessing modes

| Engine | Cells | Images | Total wall seconds | Total CPU seconds | Average CPU core utilization | Average wall s/image |
|---|---:|---:|---:|---:|---:|---:|
| `easyocr-rec` | 2 | 108 | 5.6 | 58.1 | 1037.3% | 0.0519 |
| `rapidocr-rec` | 2 | 108 | 5 | 113 | 2257.3% | 0.0463 |

CPU time is process CPU time across the full cell, including model initialization and preprocessing. Average CPU core utilization is process CPU time divided by wall time; multithreaded runs can exceed 100%. Wall time is the elapsed time for the cell.

## OCR-level slot accuracy

No OCR-only cells were run (`--no-ocr-only`).

## Per-failure detail

No slot-level OCR failures.

Inventory failures (end-to-end):

| Engine | Preprocess | Image | Mismatches |
|---|---|---|---|
| `easyocr-rec` | `current` | Screenshot (124).png | green small: 0 vs 40; red big: 43250 vs 325; red small: 40 vs 4100; yellow big: 6350 vs 35; yellow small: 0 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (125).png | green big: 605 vs 50; green small: 8209 vs 820; red big: 732580 vs 325; red small: 40 vs 4100 |
| `easyocr-rec` | `current` | Screenshot (126).png | blue big: 3608 vs 160; blue small: 8000 vs 1800; green small: 2600 vs 260; yellow big: 6 vs 10; yellow small: 2308 vs 230 |
| `easyocr-rec` | `current` | Screenshot (127).png | green small: 205 vs 20; red big: 73250 vs 325; red small: 40 vs 4100 |
| `easyocr-rec` | `current` | Screenshot (128).png | blue big: 850 vs 135; blue small: 70 vs 1700; green big: 6505 vs 50; green small: 8209 vs 820 |
| `easyocr-rec` | `current` | Screenshot (129).png | blue big: 0 vs 110; blue small: 4000 vs 1600; green big: 6505 vs 50; green small: 65005 vs 500; yellow small: 0 vs 40 |
| `easyocr-rec` | `current` | Screenshot (130).png | blue big: 7850 vs 85; blue small: 45000 vs 1500; green big: 6505 vs 50; green small: 8209 vs 820 |
| `easyocr-rec` | `current` | Screenshot (131).png | blue big: 4850 vs 85; blue small: 45000 vs 1500; green big: 6505 vs 50; green small: 8209 vs 820 |
| `easyocr-rec` | `current` | Screenshot (132).png | blue big: 60 vs 10; blue small: 46108 vs 510; green small: 205 vs 20; yellow big: 6350 vs 35; yellow small: 86908 vs 690 |
| `easyocr-rec` | `current` | Screenshot (133).png | blue big: 60 vs 10; blue small: 12009 vs 210; green big: 608 vs 50; green small: 8209 vs 820; yellow big: 8350 vs 35; yellow small: 6109 vs 610 |
| `easyocr-rec` | `current` | Screenshot (134).png | green big: 6505 vs 50; green small: 8208 vs 820; yellow big: 4350 vs 35; yellow small: 0 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (135).png | green big: 6605 vs 50; green small: 48208 vs 820; yellow small: 65700 vs 570 |
| `easyocr-rec` | `current` | Screenshot (136).png | yellow big: 4350 vs 35; yellow small: 4 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (137).png | green small: 7205 vs 20; yellow big: 4350 vs 35; yellow small: 0 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (138).png | green small: 7205 vs 20; yellow big: 4350 vs 35; yellow small: 0 vs 1000 |
| `easyocr-rec` | `current` | Screenshot (139).png | green big: 6605 vs 50; green small: 48208 vs 820; yellow big: 0 vs 10; yellow small: 64800 vs 430 |
| `easyocr-rec` | `current` | Screenshot (140).png | yellow big: 6605 vs 60; yellow small: 47950 vs 950 |
| `easyocr-rec` | `current` | Screenshot (141).png | green small: 7205 vs 20; yellow big: 6350 vs 35; yellow small: 17709 vs 770 |
| `easyocr-rec` | `current` | Screenshot (142).png | green big: 6605 vs 50; green small: 478608 vs 860; yellow small: 605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (143).png | green big: 6505 vs 50; green small: 48408 vs 840; yellow small: 6605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (144).png | green big: 6505 vs 50; green small: 48208 vs 820; yellow small: 6605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (145).png | green big: 6505 vs 50; green small: 478605 vs 860 |
| `easyocr-rec` | `current` | Screenshot (146).png | green big: 6505 vs 50; green small: 48208 vs 820 |
| `easyocr-rec` | `current` | Screenshot (147).png | green big: 6605 vs 50; green small: 48208 vs 820 |
| `easyocr-rec` | `current` | Screenshot (148).png | green small: 7205 vs 20; yellow small: 6605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (149).png | green small: 7205 vs 20; yellow small: 6605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (150).png | green small: 7205 vs 20; yellow small: 6605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (151).png | green small: 7205 vs 20; yellow small: 6605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (152).png | green small: 7205 vs 20; yellow small: 6605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (153).png | green small: 7205 vs 20; yellow small: 6605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (154).png | green small: 7205 vs 20; yellow small: 6605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (155).png | green small: 7205 vs 20; yellow small: 6605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (156).png | green small: 7205 vs 20; yellow small: 7605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (157).png | green small: 7205 vs 20; yellow small: 6605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (158).png | green small: 7205 vs 20; yellow small: 7605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (159).png | green small: 7205 vs 20; yellow small: 6605 vs 60 |
| `easyocr-rec` | `current` | Screenshot (160).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (161).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (162).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (163).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (164).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (165).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (166).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (167).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (168).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (169).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (170).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (171).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (172).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (173).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (174).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (175).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (176).png | green small: 7205 vs 20 |
| `easyocr-rec` | `current` | Screenshot (177).png | green small: 7205 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (124).png | green small: 0 vs 40; red big: 43250 vs 325; red small: 1000 vs 4100; yellow big: 65 vs 35; yellow small: 4 vs 1000 |
| `easyocr-rec` | `tight` | Screenshot (125).png | green big: 60 vs 50; green small: 1 vs 820; red big: 43250 vs 325; red small: 1000 vs 4100 |
| `easyocr-rec` | `tight` | Screenshot (126).png | blue big: 60 vs 160; blue small: 18000 vs 1800; green small: 2600 vs 260; yellow big: 6 vs 10; yellow small: 2300 vs 230 |
| `easyocr-rec` | `tight` | Screenshot (127).png | green small: 0 vs 20; red big: 43250 vs 325; red small: 1000 vs 4100 |
| `easyocr-rec` | `tight` | Screenshot (128).png | blue big: 85 vs 135; blue small: 170 vs 1700; green big: 60 vs 50; green small: 1 vs 820 |
| `easyocr-rec` | `tight` | Screenshot (129).png | blue big: 0 vs 110; blue small: 16000 vs 1600; green big: 60 vs 50; green small: 65008 vs 500; yellow small: 6 vs 40 |
| `easyocr-rec` | `tight` | Screenshot (130).png | blue big: 185 vs 85; blue small: 45000 vs 1500; green big: 60 vs 50; green small: 1 vs 820 |
| `easyocr-rec` | `tight` | Screenshot (131).png | blue big: 185 vs 85; blue small: 45000 vs 1500; green big: 60 vs 50; green small: 1 vs 820 |
| `easyocr-rec` | `tight` | Screenshot (132).png | blue big: 0 vs 10; blue small: 6100 vs 510; green small: 0 vs 20; yellow big: 85 vs 35; yellow small: 9 vs 690 |
| `easyocr-rec` | `tight` | Screenshot (133).png | blue big: 0 vs 10; blue small: 12100 vs 210; green big: 60 vs 50; green small: 1 vs 820; yellow big: 65 vs 35; yellow small: 6610 vs 610 |
| `easyocr-rec` | `tight` | Screenshot (134).png | green big: 60 vs 50; green small: 18208 vs 820; yellow big: 5 vs 35; yellow small: 4000 vs 1000 |
| `easyocr-rec` | `tight` | Screenshot (135).png | green big: 600 vs 50; green small: 18208 vs 820; yellow big: 5 vs 35; yellow small: 65700 vs 570 |
| `easyocr-rec` | `tight` | Screenshot (136).png | yellow big: 5 vs 35 |
| `easyocr-rec` | `tight` | Screenshot (137).png | green small: 620 vs 20; yellow big: 5 vs 35; yellow small: 4000 vs 1000 |
| `easyocr-rec` | `tight` | Screenshot (138).png | green small: 620 vs 20; yellow big: 5 vs 35; yellow small: 4000 vs 1000 |
| `easyocr-rec` | `tight` | Screenshot (139).png | green big: 600 vs 50; green small: 18208 vs 820; yellow big: 0 vs 10; yellow small: 640 vs 430 |
| `easyocr-rec` | `tight` | Screenshot (140).png | yellow big: 1605 vs 60; yellow small: 19508 vs 950 |
| `easyocr-rec` | `tight` | Screenshot (141).png | green small: 620 vs 20; yellow big: 5 vs 35; yellow small: 7700 vs 770 |
| `easyocr-rec` | `tight` | Screenshot (142).png | green big: 600 vs 50; green small: 18605 vs 860; yellow small: 6605 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (143).png | green big: 605 vs 50; green small: 18400 vs 840; yellow small: 1605 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (144).png | green big: 600 vs 50; green small: 18205 vs 820; yellow small: 1605 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (145).png | green big: 6600 vs 50; green small: 18605 vs 860 |
| `easyocr-rec` | `tight` | Screenshot (146).png | green big: 600 vs 50; green small: 18205 vs 820 |
| `easyocr-rec` | `tight` | Screenshot (147).png | green big: 605 vs 50; green small: 18208 vs 820 |
| `easyocr-rec` | `tight` | Screenshot (148).png | green small: 620 vs 20; yellow small: 160 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (149).png | green small: 620 vs 20; yellow small: 160 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (150).png | green small: 620 vs 20; yellow small: 1605 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (151).png | green small: 62 vs 20; yellow small: 1605 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (152).png | green small: 620 vs 20; yellow small: 1605 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (153).png | green small: 620 vs 20; yellow small: 1605 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (154).png | green small: 620 vs 20; yellow small: 1605 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (155).png | green small: 620 vs 20; yellow small: 160 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (156).png | green small: 125 vs 20; yellow small: 1605 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (157).png | green small: 620 vs 20; yellow small: 160 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (158).png | green small: 620 vs 20; yellow small: 1605 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (159).png | green small: 620 vs 20; yellow small: 1605 vs 60 |
| `easyocr-rec` | `tight` | Screenshot (160).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (161).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (162).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (163).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (164).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (165).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (166).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (167).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (168).png | green small: 1205 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (169).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (170).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (171).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (172).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (173).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (174).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (175).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (176).png | green small: 620 vs 20 |
| `easyocr-rec` | `tight` | Screenshot (177).png | green small: 620 vs 20 |

## Baseline check
