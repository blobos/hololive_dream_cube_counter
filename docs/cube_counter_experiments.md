# `cube_counter.ipynb`: revision experiment analysis

## Scope and confidence

This report compares the 105 exported revisions in [`colab-revisions/`](./colab-revisions/), from Oct 9 through Oct 22, 2026. It focuses on algorithm and configuration changes, not transient code/syntax failures. The revision snapshots retain code and comments, but notebook outputs were intentionally omitted. As a result:

- Code comments explicitly describing a problem are treated as documented failure evidence.
- Parameter changes without a written reason are described as experiments; the reason for the change is not assumed.
- The final code shows what was selected, but the omitted outputs mean we cannot prove that the final settings consistently produced correct counts.
- Revision times below are the timestamps in the exported filenames; their timezone is not recorded here.

## Executive summary

The notebook developed through four main stages:

1. **Find the screenshot region and isolate gem colors.** Crop coordinates moved as the input framing changed; OpenCV HSV masks, contours, area cutoffs, and visual debugging were tried.
2. **Read quantities.** PyTesseract was tested with different ROI crops, threshold polarity, color channels, and scaling. The comments record digit errors (`35` read as `3`, `1K` read as `4K`), followed by an EasyOCR switch.
3. **Automate whole collections.** The notebook grew from single-image experiments into a reusable batch pipeline for archives/folders, with debug output, a CLI, and later a Gradio interface.
4. **Rework detection.** Grid occupancy and a 5% color threshold replaced contour-area counting. Later revisions added pill-based occupied-slot detection, shape-solidity sizing, and optional template matching. The final default remains HSV color detection, not template matching.

## Running experiments

`tests/` is the conventional place for automated tests. The synthetic tests there are unit tests; `test_pipeline_fixture.py` is an integration/regression test because it runs the real detector and OCR against screenshots. Use `experiments/` for exploratory comparisons. Neither folder is part of the shippable counter.

The experiment runner imports the production pipeline rather than copying it:

```bash
python -m experiments.experiment_scripts.run_counter_experiments \
  --images ~/Downloads/holocube \
  --engine easyocr \
  --reader-mode production \
  --preprocess current \
  --output experiments/experiment_files/experiments/easyocr-current.json
```

The JSON report records each image's ground-truth and prediction inventories, exact-image count, mismatched labels, total absolute quantity error, elapsed time, and selected options. Run another variant with a different set of flags and compare its report. The runner uses `tests/fixtures/holocube_ground_truth.json` by default and requires a directory containing those screenshots.

For a fair comparison, change one setting at a time and keep the rest at their defaults. The report stores every option so combined experiments remain reproducible. Tesseract is optional: install the Python wrapper with `pip install pytesseract` and install the native Tesseract executable separately so it is on `PATH`.

| Area | Production baseline | Candidate to compare | Runner controls |
|---|---|---|---|
| Screenshot crop | Fixed `(363, 335, 1557, 560)` for 1920×1080 | Scale the box to the screenshot resolution, provide a custom box, or skip cropping | `--crop-mode fixed|scaled|none`, `--crop-box`, `--reference-size` |
| OCR engine | EasyOCR | Tesseract, RapidOCR, OnnxTR, SmolDocling-256M | `--engine easyocr|tesseract|rapidocr|onnxtr|smoldocling`; Tesseract also needs the `pytesseract` package and the Tesseract executable installed, the other engines have optional extras |
| EasyOCR call | `readtext()` then `recognize()` if no text is found | Compare either call alone | `--reader-mode production|readtext|recognize` |
| OCR preprocessing | Current trimmed, 3× upscaled, normalized grayscale returned as RGB | Grayscale, Otsu, inverted Otsu, red-channel Otsu, or a tight ink crop of the quantity digits | `--preprocess`, `--roi-top`, `--trim-x`, `--upscale` |
| Tesseract segmentation | Not used in production | Try another page segmentation mode | `--psm` |
| OCR character whitelist | Digits, decimal point, and `K` | Add `I`/`l` candidates when testing whether OCR confuses them with `1` | `--allowlist` |
| Gem detector | HSV colour masks | Template matching | `--detector color|template`; template mode needs `gem_templates/` |
| HSV bounds | Current tuned bounds | Earlier Oct 9 bounds or a second low-hue red band | `--color-bounds current|oct9-2019|red-wrap` |
| Color normalization | None | White-balance from the cropped quantity-pill band | `--color-normalization none|pill-neutral`; experimental, fixed-crop only |
| Slot occupancy | Light quantity-pill detection | Treat a slot as occupied when a colour mask crosses the slot threshold | `--occupancy pill|color`, `--min-slot-pct` |
| Small/big classification | Shape solidity, cutoff `0.92` | Contour area with an editable cutoff | `--size-method solidity|area`, `--area-threshold` |
| Mask morphology | 7×7 elliptical close in the current solidity classifier | No morphology, or 3×3/5×5 open and 3×3/5×5/7×7 close | `--morphology current|none|open-3|open-5|close-3|close-5|close-7` |

Examples:

```bash
# Compare the earlier Tesseract preprocessing trials
python -m experiments.experiment_scripts.run_counter_experiments \
  --images ~/Downloads/holocube --engine tesseract \
  --preprocess otsu-inverted --upscale 4 --psm 7 \
  --allowlist 0123456789Il.kK \
  --output experiments/experiment_files/experiments/tesseract-inverted-4x.json

# Test resolution-scaled cropping with the historical colour bounds
python -m experiments.experiment_scripts.run_counter_experiments \
  --images ~/Downloads/holocube --crop-mode scaled \
  --color-bounds oct9-2019 --output experiments/experiment_files/experiments/scaled-old-hsv.json

# Try the alternative occupancy and area-size heuristics
python -m experiments.experiment_scripts.run_counter_experiments \
  --images ~/Downloads/holocube --occupancy color \
  --size-method area --area-threshold 400 --morphology open-5 \
  --output experiments/experiment_files/experiments/color-occupancy-area.json

# Locate the dialog panel and per-item quantity pills; writes review overlays
python -m experiments.experiment_scripts.panel_detection \
  --images experiments/experiment_files/different_resolution/2048x921 \
  --out experiments/experiment_files/experiments/panel_overlays --save-crops

# Label those crops to build the ground truth (keys keep the original filenames)
python label_gems.py --no-crop \
  experiments/experiment_files/experiments/panel_overlays/crops \
  --state experiments/experiment_files/different_resolution/2048x921/labels.state.json \
  --export experiments/experiment_files/different_resolution/2048x921/diff_res_ground_truth.json

# Use the derived item-grid crop instead of a fixed rectangle
python -m experiments.experiment_scripts.run_counter_experiments \
  --images experiments/experiment_files/different_resolution/2048x921 \
  --ground-truth experiments/experiment_files/different_resolution/2048x921/diff_res_ground_truth.json \
  --crop-mode panel --color-normalization none \
  --output experiments/experiment_files/experiments/diff_res.json

# Count each quantity-pill row separately (wrapped dialogs, phone capture)
python -m experiments.experiment_scripts.run_counter_experiments \
  --images experiments/experiment_files/different_resolution/2048x921 \
  --ground-truth experiments/experiment_files/different_resolution/2048x921/diff_res_ground_truth.json \
  --crop-mode panel --row-aware --color-normalization none \
  --output experiments/experiment_files/experiments/diff_res_rows.json

# Same row-aware counter on the hard-coded 1080p crop box (no panel detection)
python -m experiments.experiment_scripts.run_counter_experiments \
  --images experiments/experiment_files/color_experiment_inputs/unfiltered \
  --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json \
  --crop-mode fixed --row-aware \
  --output experiments/experiment_files/experiments/unfiltered-rows-fixed.json
```

## Alternative OCR engines

The completed engine/preprocessing matrix and the exact evaluation-set description are summarized
in [OCR experiments](./ocr_experiments.md); the detailed machine-readable run is in the
[OCR engine matrix](../experiments/experiment_files/experiments/ocr_engine_matrix.md).

`--engine` accepts three more readers besides EasyOCR and Tesseract. Each lives behind an adapter in `experiments/experiment_scripts/ocr_engines.py` and returns a plain `recognize(image) -> str` callable, so it plugs into the same `ocr_recognizer` hook the production pipeline exposes.

| Engine | Adapter behavior | Notes |
|---|---|---|
| `rapidocr` | Full detect + recognize, falling back to recognition-only when the detector finds nothing | PP-OCRv6 small ONNX models ship inside the package; the detector needs context so the fallback does the real work on tight crops |
| `onnxtr` | Recognition-only (`crnn_mobilenet_v3_small`) | Its DB detectors return junk boxes on quantity crops: one box spanning several slots on wide crops, `-`/`C C` on tight ones |
| `smoldocling` | `SmolDocling-256M-preview`, prompt "What number is written here?", greedy decode | Chat markup is stripped from the output; CPU only, ~3 s per crop |

`--preprocess tight` is the second addition. It finds the bright low-saturation quantity pill inside the slot band, thresholds the ink, crops to that ink plus a 2 px pad and resizes to 40 px tall. The default `current` preprocessing is unchanged.

Measured on the 54 cropped strips in `experiments/experiment_files/cropped_output` against `unfiltered_ground_truth.json`, `--crop-mode none`, CPU only:

| Engine | `--preprocess current` | `--preprocess tight` |
|---|---|---|
| `easyocr` (production baseline) | 54/54, 17.8 s | 54/54, 85.0 s |
| `rapidocr` | 54/54, 124.7 s | **54/54, 1.9 s** |
| `onnxtr` | 37/54, 1.1 s | **53/54, 1.0 s** |
| `smoldocling` | 54/54, 853 s | **54/54, 402 s** |

Scores are exact images, then elapsed seconds for the whole 54-image set. Tight crops with a recognition-only reader are both the most accurate and by far the cheapest combination here; the production preprocessor's wide 189x423 slot image is what makes RapidOCR's detector slow and OnnxTR's detector wrong. OnnxTR's single miss is a genuine misread, `1100` → `11K`, on `Screenshot (286).png`. SmolDocling is exact on both preprocessing modes but costs about 3 s per crop — 23x the whole EasyOCR run on tight crops and 48x on the wide ones, which tokenize into more image patches.

Reproduce any cell with:

```bash
python -m experiments.experiment_scripts.run_counter_experiments \
  --images experiments/experiment_files/cropped_output \
  --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json \
  --crop-mode none --engine rapidocr --preprocess tight \
  --output experiments/experiment_files/experiments/ocr_engines/rapidocr-tight.json
```

The reports behind the table above are committed under `experiments/experiment_files/experiments/ocr_engines/` (`easyocr-current.json`, `easyocr-tight.json`, `rapidocr-current.json`, `rapidocr-tight.json`, `onnxtr-current.json`, `onnxtr-tight.json`, `smoldocling-current.json`, `smoldocling-tight.json`).

The runner's ground truth is per-image gem totals. It can compare end-to-end accuracy, but cannot distinguish an OCR error from a detection error. Isolated OCR accuracy needs per-slot ground-truth text — see [Per-slot OCR scoring](#per-slot-ocr-scoring) below. Adaptive crop detection is available as the experimental `--crop-mode panel` (`experiments/experiment_scripts/panel_detection.py`): it locates the dialog, keeps the dominant uniform-size quantity-pill cluster (ignoring text and currency pills), and derives the item-grid crop for any resolution. Review its overlays before trusting a run. The runner also has an experimental `--color-normalization pill-neutral` option for the current cropped 1080p layout. Both are disabled by default and need hand-labelled examples before their accuracy can be scored; see the [color-normalization experiment log](./color_normalization_experiments.md).

A panel crop can also wrap a dialog onto a second row: `phone_holodori_237.jpeg` holds 6 gems + 2 items, the second of which is the orb. (`phone_holodori_257.jpeg` is single-row: 4 gems and the orb.) `--row-aware` counts each quantity-pill row separately — one full-width strip per row, occupancy taken from that row's pills — and sums the per-row inventories by label. The orb is always the last item in row-major order, so in a wrapped dialog it is the final tile of the *second* row.

Row-aware counting takes its horizontal grid from a geometry provider, so it serves both segmentations. `--crop-mode panel` uses the dialog detection above; `--crop-mode fixed` keeps the hard-coded `CROP_BOX`'s left/right/pitch and measures only the rows, by scanning for quantity pills down the whole image height inside that span. The fixed crop therefore never has to be tall enough to contain a wrapped second row, and no dialog detection runs. `--crop-mode none` treats an already-cropped strip as the grid. Row 0 keeps the production gem window (`GEM_ZONE_BOTTOM_FRAC` of the crop box), so a single-row 1080p dialog is unchanged by construction; later rows reuse that height above their own pills. Row-aware still requires the colour detector and `--color-normalization none`, and the fixed provider white-balances only for pill detection, so a filtered 1080p capture still needs the experimental pill-neutral path rather than row-aware.

On the two phone captures both images are exact under the panel provider (`diff_res_rows.json`, 2/2, zero absolute error), while the single-row path still reads the 237 capture as `red small 100` / `red big 6258`. On the 54 hand-labelled 1080p screenshots the fixed provider is exact as well (`unfiltered-rows-fixed.json`, 54/54, zero absolute error), which is the same result the shipped fixed crop produces — the hard-coded path is a drop-in replacement, not a new behaviour. A re-run of the phone pair after the geometry split is `diff_res_rows-recheck.json` (still 2/2).

The 1080p set is not entirely single-row: `Screenshot (243).png` holds six gems in one row and the orb on a second row 232 px lower, i.e. a wrapped 1920x1080 dialog, and it is the image the old "last occupied slot is the orb" rule used to break. Under `--crop-mode fixed --row-aware` it counts exactly (`red small 1000`, `red big 100`, `blue small 1800`, `blue big 160`, `green small 860`, `green big 50`): the second-row strip is cut, the orb is dropped for having no dominant gem colour, and nothing is lost. That is the wrapped branch of the hard-coded provider verified against a real 1080p capture, not only against drawn dialogs.

Two limits found while checking that set:

- Pill selection is size-based, so a bright capsule that happens to match the item-pill size joins the cluster. The original 55-image yellow-filter run found one extra capsule in 7 images; that result predates removal of duplicate Screenshot 178. A rerun on the 54-image working set with row-aware counting and no color normalization scored 0/54 exact, with 164 mismatched labels and 73,803 absolute quantity error. Its per-image failures are preserved in [`yellow-rows-fixed-dedup.json`](../experiments/experiment_files/experiments/yellow-rows-fixed-dedup.json); the separate pill-neutral path scores 54/54.
- `geometry_from_crop` sizes the tile from the crop box when it sees one row, and from the column pitch when it sees several. The pitch path is what makes 243 work; the single-row path is what keeps the other 53 identical to production.

## Per-slot OCR scoring

End-to-end scores hide OCR mistakes: a slot whose digits were misread but whose total still matches can leave an image "exact". `--ocr-only` scores the OCR stage directly. It runs production detection only to find the occupied slots, reads each slot's quantity crop, and records the raw text, the parsed quantity and the engine confidence — never a gem inventory. Each reading is compared on three independent axes:

| Axis | Compares | Catches |
|---|---|---|
| Slot text | raw text vs the pill's printed text (`1K`, `1.1K`, `4.1K`) | a reader that returns the right number in the wrong form (`1000` for `1K`) or the wrong digits |
| Slot quantity | `parse_quantity(raw)` vs the true number | a misread that changes the value (`1100` → `11K`) |
| Parseable | whether `parse_quantity` yielded anything | a reader that produced no usable number at all |

The per-slot text ground truth is derived, not hand-typed. `experiments/experiment_scripts/ocr_scoring.py` reads the gem-level answer key (`unfiltered_ground_truth.json`), runs the production colour detector to learn which label sits in which slot, and assigns each slot its label's quantity. Slot order is deterministic (equal-width columns) and detection reproduces every image's label multiset exactly, so the mapping is unambiguous. It is only valid when a label appears once per image — duplicate labels share one total in the answer key, so those images are emitted as a draft with `"reviewed": false` for a human to correct instead of guessed at. Every image records its `derivation` block (occupied slots, dropped slots, detected vs expected label counts) so the mapping stays auditable.

Regenerate the ground truth with:

```bash
python -m experiments.experiment_scripts.ocr_scoring
```

That writes `experiments/experiment_files/color_experiment_labels/unfiltered_slot_ground_truth.json` (all 54 images, 136 slots derived, no manual review needed). Score one engine cell with:

```bash
python -m experiments.experiment_scripts.run_counter_experiments \
  --images experiments/experiment_files/cropped_output \
  --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json \
  --crop-mode none --engine onnxtr --preprocess tight \
  --ocr-only --verbose \
  --output experiments/experiment_files/experiments/ocr_engines/onnxtr-tight-ocr.json
```

OnnxTR tight reports 135/136 exact slot texts, and the single failure is the same `1100` → `11K` misread that costs it its one end-to-end image — now visible at the slot that caused it. Engines expose confidence differently (RapidOCR and OnnxTR per line, SmolDocling via the greedy token scores); EasyOCR has none and reports `—`.

## The matrix runner

`experiments/experiment_scripts/ocr_engine_matrix.py` crosses every engine with every preprocessing mode and writes one report:

```bash
python -m experiments.experiment_scripts.ocr_engine_matrix \
  --engines onnxtr,rapidocr,easyocr,smoldocling \
  --preprocess current,tight --crop-mode none
```

It reuses `run_experiment()`/`run_ocr_only()` rather than shelling out, so each cell is exactly the JSON a hand-run command writes and stays reproducible from its recorded `options`. Models load once for the whole matrix (the engine caches in `ocr_engines` are reset a single time), so SmolDocling is not reloaded per cell. It is resumable: a cell whose output JSON exists and whose recorded options match the request is loaded instead of recomputed, unless `--force` is given — a crash mid-SmolDocling never costs the earlier cells. `--limit N` scores only the first N images for a cheap smoke test; Tesseract is probed and skipped with a reason instead of failing the run.

The report is written to `experiments/experiment_files/experiments/ocr_engine_matrix.md` with a matching `.json` index, and per-cell JSONs live under `experiments/experiment_files/experiments/matrix/`. It leads with a correctness-and-cost table, then the OCR-level slot table, then a per-failure listing (image, slot, label, expected text, raw text) so a lost point can be traced to the exact digits. Every timing is labelled CPU-only: this machine has no usable CUDA device (`torch.cuda.is_available()` is `False` — a CUDA 13 torch build against a 12.4 driver).

Run the automated tests with:

```bash
python -m pytest tests -q
```

This tests the unit helpers and production regression suite. The experiment runner is an opt-in evaluation tool, not a unit test and not part of the release.

## Chronological experiment log

| Date/time | Component | Experiment or change | Failure evidence and what followed |
|---|---|---|---|
| Oct 9, 19:19–19:38 | Screenshot crop | Started with `(1006, 10, 1903, 710)` (897×700), then narrowed to `(1183, 237, 1722, 370)` (539×133), and moved the top edge to `273` (539×97). | No reason is written beside these edits. They show iterative retargeting of the region, but the exports do not show the source image dimensions or the visual result. See [19:19](./colab-revisions/cube_counter_2026-10-09_1919_r001.ipynb), [19:34](./colab-revisions/cube_counter_2026-10-09_1934_r001.ipynb), and [19:38](./colab-revisions/cube_counter_2026-10-09_1938_r001.ipynb). |
| Oct 9, 19:42–20:19 | Color masks | Added OpenCV HSV masks, then hand-tuned per-color bounds. Early experiments also used contours to distinguish gem sizes. | The code includes visual mask display and runs against `Screenshot (53).png` and `Screenshot (20).png`; no numeric accuracy results survive. |
| Oct 9, 20:22–20:51 | Size/noise detection | Introduced contour-area cutoffs (`MIN_GEM_AREA=100`, `BIG_GEM_AREA=1200`); added bounding boxes and morphological opening. Tried a 3×3 kernel, changed it to 5×5, then returned to 3×3. | The snapshots prove parameter trials, but do not say which visual artifacts motivated each adjustment. See [20:22](./colab-revisions/cube_counter_2026-10-09_2022_r001.ipynb), [20:27](./colab-revisions/cube_counter_2026-10-09_2027_r001.ipynb), [20:47](./colab-revisions/cube_counter_2026-10-09_2047_r001.ipynb), and [20:51](./colab-revisions/cube_counter_2026-10-09_2051_r001.ipynb). |
| Oct 9, 20:56 | Slot detection | Added six-column grid detection: count white pixels in each color mask and treat a slot as occupied at `min_pct_threshold=5.0`. | This replaces reliance on finding/classifying individual contours as the core slot detector. No failure reason is written. See [20:56](./colab-revisions/cube_counter_2026-10-09_2056_r001.ipynb). |
| Oct 9, 21:01–21:29 | PyTesseract OCR | Tried reading the bottom 20% of each slot, initially with grayscale and inverted Otsu thresholding. Follow-up revisions tried non-inverted Otsu, red-channel processing, 4× bicubic upscaling, padding, and a badge-mask/tight-crop branch. | These are successive preprocessing experiments, but most have no recorded outcome. See [21:01](./colab-revisions/cube_counter_2026-10-09_2101_r001.ipynb), [21:15](./colab-revisions/cube_counter_2026-10-09_2115_r001.ipynb), [21:18](./colab-revisions/cube_counter_2026-10-09_2118_r001.ipynb), and [21:29](./colab-revisions/cube_counter_2026-10-09_2129_r001.ipynb). |
| Oct 9, 22:20 | Screenshot crop | Changed the crop to `(363, 335, 1557, 560)` (1194×225). This is the crop retained in the latest main pipeline. | This large coordinate/shape change is consistent with a different screenshot framing or scale, but the notebook does not record the source resolution or explicitly explain the change. See [22:20](./colab-revisions/cube_counter_2026-10-09_2220_r001.ipynb) and [latest revision](./colab-revisions/cube_counter_2026-10-22_1322_r001.ipynb). |
| Oct 9, 22:39–22:49 | OCR accuracy/library | Added parsing for `K/M/B` quantities. A comment says 3× upscaling was intended to fix Tesseract dropping digits, e.g. `35` → `3`. At 22:46 the notebook added EasyOCR; by 22:49 its comment says the change was to stop `1K` being read as `4K`. EasyOCR processing tried 2× and then 3× upscaling, with `text_threshold=0.5` and `low_text=0.3`. | These are the clearest documented OCR failures and responses. The code records the goal of the EasyOCR change, not proof in retained outputs that it fixed every case. See [22:39](./colab-revisions/cube_counter_2026-10-09_2239_r001.ipynb), [22:46](./colab-revisions/cube_counter_2026-10-09_2246_r001.ipynb), and [22:49](./colab-revisions/cube_counter_2026-10-09_2249_r001.ipynb). |
| Oct 9, 23:09 onward | Batch workflow | Added per-image counting, folder totals, ordered output, and manual extra-gem entry. Later revisions consolidated image/archive processing and debug support. | This is an automation/productivity addition rather than a documented algorithm failure. |
| Oct 21, 16:32–17:34 | Reusable pipeline/UI | Consolidated the code into a configurable pipeline and CLI; added recursive ZIP/7z handling, a `--no-crop` path, debug images, and a Gradio upload UI for multiple archives and manual extras. | No explicit failure is recorded as the reason for these additions. See [pipeline/UI revision](./colab-revisions/cube_counter_2026-10-21_1632_r001.ipynb) and [later UI revision](./colab-revisions/cube_counter_2026-10-21_1734_r001.ipynb). |
| Oct 22, 12:16 | Occupancy and size classification | Added pill-based occupied-slot detection and shape-solidity classification. A 7×7 elliptical closing bridges gaps in masks; solidity `>=0.92` means small, otherwise big. The last occupied slot can be skipped as the orb. | The code explicitly says raw pixel counts did not separate sizes reliably because color masks cover different amounts for different colors. This is the clearest documented reason for replacing area-based size classification. See [12:16](./colab-revisions/cube_counter_2026-10-22_1216_r001.ipynb). |
| Oct 22, 12:16 onward | Alternative detector | Added an optional template-matching route using saved gem patches and a `0.85` match-score cutoff. | It remains an alternative; the latest config selects `DETECTOR="color"`. No reason or comparative result for preferring color over templates is recorded. |
| Oct 22, 12:16–12:40 | OCR ROI/performance | Changed the text ROI start from 80% to 72% of strip height. The comment explicitly says 80% cut the digits in half. The final path uses 3× upscaling, trims 15% from each side, normalizes contrast, and first tries EasyOCR recognition without text detection, falling back to `readtext()`. | The ROI change has an explicit failure reason. The recognition shortcut is described as faster; the fallback remains for cases where `recognize()` fails. See [12:16](./colab-revisions/cube_counter_2026-10-22_1216_r001.ipynb) and [12:40](./colab-revisions/cube_counter_2026-10-22_1240_r001.ipynb). |
| Dec 3 | Multi-row dialogs | Added `--row-aware` to the experiment runner and `experiments/experiment_scripts/row_counting.py`: locate the panel, cut one full-width strip per quantity-pill row, count each row separately, then sum the per-row inventories by label. | On `phone_holodori_237.jpeg` the two-row crop was read as one strip: `find_occupied_slots` returned `[0, 1]`, so `--crop-mode panel` predicted `red small 100` / `red big 6258` and scored 1/2. Row-aware counting scores 2/2 exact (`diff_res_rows.json`); the orb is still dropped by the colour-dominance check. |
| Dec 3 | Row-aware geometry provider | Split row-aware counting from dialog detection: `row_counting.geometry_from_crop` keeps the hard-coded `CROP_BOX`'s left/right/pitch and measures only the pills/rows down the whole image height, so the fixed 1080p path can count wrapped dialogs without a taller crop or any panel detection. `build_row_strips` now carries an explicit per-row gem window (row 0 = the production `GEM_ZONE_BOTTOM_FRAC` window of the crop box), and a pill that maps outside the six-column grid prints a warning instead of being dropped silently. | The 54-image unfiltered 1080p set is 54/54 exact under `--crop-mode fixed --row-aware` (`unfiltered-rows-fixed.json`, zero absolute error), matching the shipped counter, and the phone pair stays 2/2 (`diff_res_rows-recheck.json`). That set does contain one wrapped 1080p dialog — `Screenshot (243).png`, six gems then the orb on a second row 232 px lower — so the wrapped branch is verified on a real capture, not only on drawn dialogs. The original yellow-filter result is historical and was measured on 55 images; the deduplicated unnormalized rerun scored 0/54 exact (`yellow-rows-fixed-dedup.json`). |

## HSV color-bound states

The values below are OpenCV HSV `(H, S, V)` lower/upper bounds. `H` uses OpenCV's 0–179 scale. These are the distinct valid states visible in the notebook's color-bound function; transient malformed code is excluded.

| First visible | Blue | Green | Yellow | Red/orange |
|---|---|---|---|---|
| Oct 9, 19:49 | `[100,50,50]–[130,255,255]` | `[35,50,50]–[85,255,255]` | `[20,50,50]–[35,255,255]` | Initially orange `[10,50,50]–[20,255,255]` |
| Oct 9, 19:53 | same | same | same | Replaced orange with red `[0,50,50]–[10,255,255]` |
| Oct 9, 20:19 | `[95,80,80]–[125,255,255]` | `[40,100,100]–[80,255,255]` | `[12,150,120]–[28,255,255]` | `[0,150,100]–[10,255,255]` |
| Oct 9, 20:22 | Broadened to `[85,40,80]–[135,255,255]` | unchanged | unchanged | unchanged |
| Oct 19, 22:39 | `[95,120,80]–[125,255,255]` | `[60,120,80]–[95,255,255]` | `[18,120,100]–[38,255,255]` | Red was corrected in the next valid state |
| Oct 19, 22:43 → latest | same | same | same | `[160,60,80]–[179,255,255]`; low-hue `[0,60,80]–[10,255,255]` is mentioned as an optional second band but left commented |

At 19:49, `threshold_percent` could expand or narrow every bound; its default was `0`. That percentage-based adjustment was later replaced by explicit hand-tuned bounds. The stated intent was to isolate vibrant colors from pale UI backgrounds; the reasons for the individual numeric changes are otherwise not documented. The final bound function and comments are in [the Oct 21 consolidated pipeline](./colab-revisions/cube_counter_2026-10-21_1632_r001.ipynb).

## Other thresholds and final settings

| Component | Experiments/states | Latest selected setting |
|---|---|---|
| Contour filtering | Early `area > 50`, then an area split around `400`; later explicit `MIN_GEM_AREA=100` and `BIG_GEM_AREA=1200`. | Area is no longer the size classifier. |
| Grid color occupancy | `min_pct_threshold=5.0` was introduced for the percentage of mask pixels in a slot. | `MIN_SLOT_PCT=5.0`; the strongest mask must cover at least 2.1 times as many pixels as the runner-up (`MIN_COLOR_DOMINANCE=2.1`). |
| Occupied-slot detection | Added using the light quantity pill: inspect 73–89% of strip height and require at least 50% light/low-saturation pixels. The previous last-slot orb assumption dropped real gems in the final slot. | All occupied slots are checked; mixed-color tiles such as the orb are ignored. `PILL_ZONE_FRAC=(0.73,0.89)`, `PILL_MIN_FRAC=0.5`; light pixels use `S<50`, `V>190`. |
| Small/big classification | Area thresholds were replaced because area was inconsistent across color masks. | Morphological close with a 7×7 ellipse; `SIZE_SOLIDITY_THRESHOLD=0.92` means small. |
| Template matching | Added as another possible detector. | `TEMPLATE_MIN_SCORE=0.85`, but `DETECTOR="color"` remains selected. |
| OCR detector | EasyOCR `readtext()` with `text_threshold=0.5`, `low_text=0.3`; later a recognition-only path was attempted. | The current `cube_counter.py` uses `readtext()` first and calls `recognize()` only if it finds no text. The experiment runner can compare that production behavior with either call alone. |

## OCR experiment chain

1. **Tesseract baseline (Oct 9, 21:01):** crop the bottom 20% of a slot; grayscale; inverted Otsu; restrict recognition to digits.
2. **Polarity/channel/preprocessing trials:** switch to non-inverted Otsu (21:15), then red-channel processing, 4× bicubic enlargement and padding (21:18); another branch tried thresholding the badge mask, a tight badge crop, and 20-pixel white padding (21:29). No retained comments say which of these variants performed best.
3. **Tesseract digit-read issue (22:39):** the code comment says 3× enlargement was to address `35` being read as `3`. A later branch tried red-channel Otsu and added `I`/`l` to the whitelist as alternatives for `1` (22:41). These are documented attempted fixes; the snapshots do not establish that either one worked.
4. **EasyOCR switch (22:46–22:49):** replaced Tesseract for the main OCR route. It began at 2×, moved to 3×, used a digits/decimal/`K` allowlist, and added EasyOCR text thresholds. The comment identifies `1K` → `4K` as the problem this was intended to address. This is the strongest evidence of a library switch motivated by recognition quality.
5. **Current OCR crop (Oct 21–22):** text ROI initially began at 80% of strip height, then moved to 72% because the 80% crop cut digits in half. Final preprocessing trims 15% of each slot's width, enlarges 3×, normalizes grayscale contrast, converts back to RGB, and uses EasyOCR.
6. **Current OCR execution:** the production code calls `readtext()` on the isolated quantity, then tries `recognize()` if no text was found. The parser supports `K`, `M`, and `B` suffixes. The allowlist is still `"0123456789.kK"`, so OCR itself is not configured to recognize `M` or `B` even though the parser can parse them. The experiment runner exposes `production`, `readtext`, and `recognize` modes.

The latest main OCR configuration is in [the final revision](./colab-revisions/cube_counter_2026-10-22_1322_r001.ipynb). Older Tesseract code/comments remain in earlier or experimental notebook cells; their presence does not mean the latest main function uses Tesseract.

## Gem-detection and framework-family experiments

The experiments above all vary the *quantity OCR*. A later round varied the *gem detector* instead, and added the framework families that compete with the hand-written HSV masks rather than with the OCR engines. The full write-up is in [Framework families](./framework_families.md); the short version:

The pretrained segmentation comparison has its own report in
[segmentation experiments](./segmentation_experiments.md).

| What was measured | Result |
|---|---|
| CLIP ViT-B/32 zero-shot gem classification | 128/136 slot labels, 39/54 exact inventories. Cannot reject the orb (no open-set mechanism), and gem/orb confidence overlap so no threshold separates them. |
| `fcn_resnet50` as an HSV-mask replacement | A usable mask on 2/189 slots. COCO assigns 99.8% background to a gem tile. |
| `deeplabv3_mobilenet_v3_large` as an HSV-mask replacement | A usable mask on 72/189 slots, but only 22% size agreement with HSV. |
| HSV bound provenance from 136 labelled slots | The shipped saturation floor of 120 keeps only 51-88% of each class's own pixels, and red genuinely crosses the hue wrap. |

The architectural detail that matters for the framework review: **EasyOCR and RapidOCR are different recogniser families**, not two packagings of one. EasyOCR's `english_g2.pth` contains bidirectional `SequenceModeling` LSTM weights; RapidOCR's `PP-OCRv6_rec_small.onnx` contains 57 Conv and 13 MatMul ops and **zero** LSTM or GRU. SmolDocling is a generative Idefics3 VLM. That gives three recogniser families before CLIP and segmentation are counted.

## What was actually verified, and what is missing

### Evidence of hands-on tests

- The early cells repeatedly load `Screenshot (53).png` and `Screenshot (20).png`, apply HSV masks, inspect slot percentages, draw bounding boxes, and display OCR crops.
- Later cells run one-image and folder-level counting, then print cumulative totals. Debug mode saves color masks and OCR crops.
- Comments document three concrete problems that drove changes: Tesseract dropped a digit (`35` → `3`); EasyOCR was introduced to address `1K` → `4K`; and the 80%-height OCR crop cut digits in half.
- These are signs of iterative visual/manual verification. The comments do not preserve a before/after count or a written record of what you saw in the images.

### Limits of the reconstruction

- There are no formal assertions, `pytest`/`unittest` cases, or explicit ground-truth-versus-prediction comparisons in the 105 snapshots.
- Outputs were omitted when the notebooks were exported. Consequently, the actual masks, OCR strings, printed totals, and success/failure of the final settings are unavailable for this analysis.
- The crop changed from 897×700, through smaller strips, to 1194×225. This supports your recollection that the input framing/size changed, but the notebook does not record the original image dimensions or explain the reason for each crop edit.
- The many HSV edits show color-tuning experiments, but except for the general pale-background comment, the snapshots do not state which colors were being missed or falsely detected at each state. It would be inaccurate to label every changed bound a proven failure or to claim the final values were quantitatively validated.

**Bottom line:** the final chosen approach is HSV color detection plus pill-based slot detection and shape-solidity sizing, with EasyOCR for quantities, 3× OCR scaling, the `(363,335,1557,560)` screenshot crop, and optional template detection left disabled. The recorded comments explain some key fixes, but the missing notebook outputs prevent proving that the final pipeline passed a visual or ground-truth accuracy check.
