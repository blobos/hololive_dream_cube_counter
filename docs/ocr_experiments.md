# OCR engine experiments

This report covers quantity-text recognition experiments. Gem detection and
pretrained segmentation results are documented separately in
[`segmentation_experiments.md`](./segmentation_experiments.md); a cross-family
overview is in [`framework_families.md`](./framework_families.md).

## Evaluation set

The OCR matrix used 54 cropped strips from
`experiments/experiment_files/cropped_output`, with the per-image inventory
labels in
`experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json`.
Those files are `Screenshot (237).png` through `Screenshot (289).png`, plus
`Screenshot (326).png`.
The isolated OCR scoring used the same 54 images and 136 labelled quantity
slots, with slot text in
`experiments/experiment_files/color_experiment_labels/unfiltered_slot_ground_truth.json`.
These are unfiltered 1920x1080 captures. The source archives and generated crops
are local experiment inputs; the tracked 8-image sample fixture is a separate
fresh-clone regression set.

## Engine and preprocessing matrix

Each engine was compared with the production `current` preprocessing and a
`tight` quantity-ink crop. The inventory score counts exact whole-image
inventories; the slot score compares OCR text directly with the printed
quantity. All timings are CPU wall-clock measurements and depend on machine
load.

| Engine | Current inventory | Tight inventory | Current slot text | Tight slot text |
|---|---:|---:|---:|---:|
| EasyOCR | 54/54 | 54/54 | 136/136 | 136/136 |
| RapidOCR | 54/54 | 54/54 | 136/136 | 136/136 |
| OnnxTR | 37/54 | 53/54 | 116/136 | 135/136 |
| SmolDocling | 54/54 | 54/54 | 136/136 | 136/136 |

`tight` preprocessing reduced RapidOCR's time from 83.4 s to 2.05 s for the
matrix run. OnnxTR's remaining tight-crop error is a real quantity change:
`1.1K` was read as `11K` on `Screenshot (286).png`. EasyOCR and RapidOCR both
matched every labelled slot in this set; the results do not establish that
either will do so on other layouts or capture conditions.

The machine did not have a usable CUDA device. See the committed
[unfiltered OCR matrix report](../experiments/experiment_files/experiments/ocr_engine_matrix.md)
for full per-failure details, confidence values, timings, and baseline checks.

## Cross-cohort inventory matrix

The same four engines and preprocessing modes were also run on the deduplicated
yellow-filter set, the phone captures, and the dual-row captures. Each cohort
uses the crop and color-normalization settings appropriate to its layout. These
are end-to-end inventory scores; only the unfiltered set has per-slot OCR text
labels, so the 136/136 slot-text result above must not be generalized to the
other cohorts.

| Engine | Preprocess | Unfiltered (54) | Yellow (54) | Phone (2) | Dual-row (3) | Aggregate (113) |
|---|---|---:|---:|---:|---:|---:|
| EasyOCR | current | 54/54 | 54/54 | 2/2 | 3/3 | 113/113 |
| EasyOCR | tight | 54/54 | 54/54 | 2/2 | 3/3 | 113/113 |
| RapidOCR | current | 54/54 | 53/54 | 1/2 | 2/3 | 110/113 |
| RapidOCR | tight | 54/54 | 54/54 | 2/2 | 3/3 | 113/113 |
| OnnxTR | current | 37/54 | 42/54 | 0/2 | 0/3 | 79/113 |
| OnnxTR | tight | 53/54 | 41/54 | 0/2 | 3/3 | 97/113 |
| SmolDocling | current | 54/54 | 54/54 | 2/2 | 3/3 | 113/113 |
| SmolDocling | tight | 54/54 | 54/54 | 2/2 | 3/3 | 113/113 |

The aggregate is a descriptive sum across 113 images, not a controlled
single-layout benchmark: the yellow cohort uses pill-neutral normalization,
the phone cohort uses panel crops, and the dual-row cohort uses fixed crops
with row-aware counting. Read each cohort column separately when comparing
layout behavior.

The alternate-cohort reports include per-image inventory mismatches and engine
failures:

- [Yellow-filter, pill-neutral](../experiments/experiment_files/experiments/ocr_engine_matrix_yellow_filter_pill_neutral.md)
- [Phone, panel crop and row-aware](../experiments/experiment_files/experiments/ocr_engine_matrix_phone_panel_rows.md)
- [Dual-row, fixed crop and row-aware](../experiments/experiment_files/experiments/ocr_engine_matrix_dual_rows.md)

## Recognition-only ablation (detection disabled)

EasyOCR (CRAFT) and RapidOCR (`PP-OCRv6_det_small` plus the
`ch_ppocr_mobile_v2.0_cls_mobile` orientation classifier) both run a text
detector before recognition by default. OnnxTR is already recognition-only, and
SmolDocling-256M (SmolVLM-256M) is a single-stage generative VLM with no
separate text detector to disable.

To test whether detection can be turned off on already-cropped quantity pills,
two dedicated recognition-only adapters were added in
`experiments/experiment_scripts/ocr_engines.py`:

- `easyocr-rec`: constructs `easyocr.Reader(["en"], detector=False)` and calls
  `reader.recognize()` directly (CRAFT is never loaded or run).
- `rapidocr-rec`: constructs its own `RapidOCR` instance with
  `Global.use_det=False`, `Global.use_cls=False`, `Global.use_rec=True`
  (neither the detector nor the orientation classifier is loaded or run).

### Unfiltered inventory and slot-text scores (54 images, 136 slots)

| Engine | Preprocess | Exact images | Slot texts | Slot quantities | Parseable | Mean confidence | Wall time |
|---|---|---:|---:|---:|---:|---:|---:|
| `easyocr-rec` | `current` | 0/54 | 0/136 (0.0%) | 0/136 (0.0%) | 131/136 | 0.134 | 1.25 s |
| `easyocr-rec` | `tight` | 0/54 | 5/136 (3.68%) | 14/136 (10.29%) | 136/136 | 0.241 | 1.20 s |
| `rapidocr-rec` | `current` | 54/54 | 136/136 (100.0%) | 136/136 (100.0%) | 136/136 | 0.995 | 1.07 s |
| `rapidocr-rec` | `tight` | 54/54 | 136/136 (100.0%) | 136/136 (100.0%) | 136/136 | 1.000 | 0.683 s |

### Cross-cohort inventory scores (113 images)

| Engine | Preprocess | Unfiltered (54) | Yellow (54) | Phone (2) | Dual-row (3) | Aggregate (113) |
|---|---|---:|---:|---:|---:|---:|
| `easyocr-rec` | `current` | 0/54 | 0/54 | 0/2 | 0/3 | 0/113 |
| `easyocr-rec` | `tight` | 0/54 | 0/54 | 0/2 | 0/3 | 0/113 |
| `rapidocr-rec` | `current` | 54/54 | 54/54 | 1/2 | 2/3 | 111/113 |
| `rapidocr-rec` | `tight` | 54/54 | 54/54 | 2/2 | 3/3 | 113/113 |

Findings:

- **EasyOCR requires CRAFT even on `tight` crops.** `tight_text_crop` takes the
  rectangular bounding box of the rounded quantity pill and applies Otsu
  thresholding, which retains the dark curved corners of the capsule at the
  left and right edges. Without CRAFT to localize the interior glyphs, EasyOCR's
  CRNN reads those borders as spurious leading and trailing digits (e.g., `100`
  → `21009`, `1K` → `71K9`, `1.8K` → `61.8K9`), dropping exact inventory
  accuracy from `113/113` to `0/113`.
- **RapidOCR improves when detection and orientation classification are off.**
  `rapidocr-rec` with `tight` matches `113/113` across all four cohorts and
  `136/136` slot texts (mean confidence `1.000`) in `0.683 s` on unfiltered
  (`0.0126 s/image`) — about 3× faster than `rapidocr / tight` (`2.05 s`) and
  122× faster than `rapidocr / current` (`83.4 s`). On `current`, turning
  detection off cuts unfiltered wall time from `83.4 s` to `1.07 s` (~78×
  faster) and resolves the yellow-filter mismatch (`53/54` → `54/54`,
  `111/113` overall).
- **Mutable-state note on the default `rapidocr` adapter:** `RapidOCR.__call__`
  mutates `use_det` and `use_cls` in place when called with overrides. In the
  earlier combined matrix run, once `rapidocr / tight` triggered a fallback
  call (`use_det=False, use_cls=False`), the cached engine remained
  recognition-only for the later `ocr-only` `current` cell (`1.46 s`).
  `rapidocr-rec` avoids this by holding an isolated cache entry.

Recognition-only matrix reports:

- [Unfiltered (inventory + 136-slot OCR-only)](../experiments/experiment_files/experiments/ocr_engine_matrix_rec_only.md)
- [Yellow-filter, pill-neutral](../experiments/experiment_files/experiments/ocr_engine_matrix_rec_only_yellow_filter_pill_neutral.md)
- [Phone, panel crop and row-aware](../experiments/experiment_files/experiments/ocr_engine_matrix_rec_only_phone_panel_rows.md)
- [Dual-row, fixed crop and row-aware](../experiments/experiment_files/experiments/ocr_engine_matrix_rec_only_dual_rows.md)

## Sampled CPU and runtime profile

To compare compute cost separately from the full accuracy matrix, each engine
was run on the first two images in each cohort with both preprocessing modes:
16 image evaluations and 8 cells per engine. The selected filenames and
per-cell measurements are recorded in the
[unfiltered](../experiments/experiment_files/experiments/ocr_compute_profile_unfiltered.md),
[yellow-filter](../experiments/experiment_files/experiments/ocr_compute_profile_yellow_filter.md),
[phone](../experiments/experiment_files/experiments/ocr_compute_profile_phone.md),
and [dual-row](../experiments/experiment_files/experiments/ocr_compute_profile_dual_row.md)
reports.

| Engine | Sample exact | Wall time | Process CPU time | Average CPU core use | Wall time / image |
|---|---:|---:|---:|---:|---:|
| EasyOCR | 16/16 | 6.52 s | 159.14 s | 2439.6% | 0.408 s |
| RapidOCR | 15/16 | 18.43 s | 540.34 s | 2932.5% | 1.152 s |
| OnnxTR | 6/16 | 0.97 s | 20.01 s | 2061.0% | 0.061 s |
| SmolDocling | 16/16 | 221.72 s | 4247.81 s | 1915.9% | 13.857 s |

This is a two-image-per-cohort sample benchmark, not a replacement for the
full-cohort accuracy results above. Timings are CPU-only on this machine.
Process CPU time covers the whole cell, including initialization and
preprocessing; model initialization is charged to the first cell for each
engine in each cohort, and that model is reused by both preprocessing cells.
Average CPU core use is `process CPU seconds / wall seconds * 100`; it can
exceed 100% when an engine uses multiple CPU threads.

## OCR debug visualizations

The debug batch is separate from the compute profile. It generated two
visualizations for every engine, preprocessing mode, and cohort, choosing a
reported inventory failure plus a correct sample where possible. Outputs are
organized under
`experiments/experiment_files/debug/<engine>/<preprocess>/<cohort>/<sample>/`;
the [manifest](../experiments/experiment_files/debug/ocr_debug_manifest.json)
records each sample and output directory. Row-aware cohorts contain one
subfolder per detected row.

## Recognizer families

The comparison represents three OCR recognizer families, verified from the
downloaded model weights rather than inferred from package names:

| Engine | Recognizer family | Notes |
|---|---|---|
| EasyOCR | CNN + bidirectional LSTM + CTC | Production reader |
| RapidOCR (PP-OCRv6) | Fully convolutional / attention CTC | No LSTM or GRU operators |
| OnnxTR | CRNN | A separate implementation in the CNN + recurrent family |
| SmolDocling | Generative Idefics3 vision-language model | Exact on this set, but much slower |

OnnxTR is retained in the matrix report as historical comparison data. It is
not part of the current production path.

## Reproduce

Run the complete matrix, resuming matching saved cells:

```bash
python -m experiments.experiment_scripts.ocr_engine_matrix \
  --engines onnxtr,rapidocr,easyocr,smoldocling \
  --preprocess current,tight --crop-mode none
```

Run the recognition-only ablation on the unfiltered cohort:

```bash
python -m experiments.experiment_scripts.ocr_engine_matrix \
  --engines easyocr-rec,rapidocr-rec \
  --preprocess current,tight --crop-mode none \
  --output-dir experiments/experiment_files/experiments/matrix/rec-only-unfiltered \
  --report experiments/experiment_files/experiments/ocr_engine_matrix_rec_only.md
```

For a quick smoke test, add `--limit 5`. To regenerate the independent
per-slot ground truth and score a single OCR configuration, use:

```bash
python -m experiments.experiment_scripts.ocr_scoring
python -m experiments.experiment_scripts.run_counter_experiments \
  --images experiments/experiment_files/cropped_output \
  --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json \
  --crop-mode none --engine onnxtr --preprocess tight \
  --ocr-only --verbose \
  --output experiments/experiment_files/experiments/ocr_engines/onnxtr-tight-ocr.json
```

The historical OCR changes in the original notebook are recorded in
[`cube_counter_experiments.md`](./cube_counter_experiments.md). The remaining
submission tasks and any future experiments are tracked separately in
[`todo.md`](../todo.md); the cohort matrices above record the OCR comparisons
completed to date.
