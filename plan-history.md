# Plan history

## 2026-11-29 — Initial variable-resolution crop plan

- Moved the crop, eye-safe/Flux, and orb-handling notes from `brainstorm.md` into
  the plan as an experiment, implementation tasks, and a deferred experiment.
- Put a diagnostic crop comparison and visual review before production changes:
  the 2048x921 samples use a wider aspect ratio and one wraps items to a second
  row, while the production counter expects six equal-width slots.
- Kept the 1920x1080 crop as the compatibility baseline. No production code was
  changed.

## 2026-11-29 — Preliminary four-image crop probe

- Compared the existing 1080p crop, proportional scaling, and a temporary
  dialog-relative candidate on the supplied screenshots.
- The candidate dialog and grid bounds included all tiles and quantity pills in
  all four samples. Proportional scaling missed the second row in the two-row
  phone image.
- Kept production integration blocked pending review and broader validation:
  the probe depends on a normalized sample point and brightness thresholds.
- The diagnostic overlays are in the session files directory, not the
  repository.

## 2026-11-29 — Moved color-cast work into the crop phase

- Added the two warm-filter screenshots to the early geometry experiment because
  their color cast affects both gem HSV classification and the panel appearance.
- A sample-relative panel-color probe found the panel in both warm screenshots,
  with approximate bounds `(231, 107, 1136, 689)`, but the broad grid crop
  included a `Macro Started` label. The plan now requires isolating tile regions
  rather than treating the entire horizontal band as gem-only.
- Added a neutral-patch experiment. Warm quantity-pill patches are strongly
  red/yellow shifted; a preliminary per-channel adjustment moved one green gem's
  hue closer to an unfiltered sample. These were not matched captures, so no
  correction is approved for production.
- Rejected a single "whitest pixel" as a production reference. The sampled
  bright-pixel percentile was clipped in red; compare robust known UI patches
  against that estimate instead.
- Checked quantity-pill patches in the four filter-off images: their median BGR
  values were within a channel spread of 5-8. The two warm samples had a spread
  of 106, supporting the pill background as a candidate neutral swatch. The
  warm pair is only one similar cast level; added controlled synthetic casts as
  a limited model test, not as proof of real filter behavior.
- The user identified the four prior screenshots as filter-off controls. The
  plan now uses their stable pill colors as the reference and asks whether the
  two warm screenshots represent the same cast intensity.

## 2026-11-29 — Started accuracy-led color normalization experiments

- Extracted the local screenshot archives into ignored `temp/color_experiment_inputs/`:
  54 filter-off and 55 yellow-filter images, all 1920x1080.
- Added an opt-in `pill-neutral` white-balance candidate to the development
  experiment runner. It samples the median of bright pixels in the existing
  quantity-pill band, targets the filter-off reference `[238, 233, 233]`, and
  applies gains before both pill occupancy and HSV gem thresholds. Production
  `cube_counter.py` remains unchanged; missing pill references fail visibly.
- Detector-only smoke check: the filter-off set had 189 occupied slots and 135
  color-classified slots with or without normalization. On the yellow-filter
  set, the current detector found none before normalization; the candidate found
  182 occupied and 127 color-classified slots. These counts are not accuracy
  results and still need comparison to hand-verified labels.
- The archived yellow-filter set has a median pill reference of `[127, 179,
  233]`, similar across all 55 screenshots, so it does not provide multiple
  real cast strengths. The candidate clipped an average of 6.98% of pixels in
  the yellow strips, with a 19.16% maximum; inspect that effect and validate
  labels before accepting the method.
- Added [color_normalization_experiments.md](docs/color_normalization_experiments.md)
  for the labeling protocol and human-readable run log. Per-run JSON reports
  keep detailed options, per-image scores, gains, and clipping diagnostics under
  ignored `temp/experiments/`.

## 2026-11-29 — Added human labeling checklist

- Added separate `label_gems.py` and export commands for the filter-off and
  yellow-filter datasets at the top of `plan.md`.
- The commands use distinct temporary state and answer-key paths, preserving
  existing label files and making the paired accuracy runs reproducible.

## 2026-12-13 — Second wrapped 1080p example; labeller fix

- Added three hand-labelled 1920x1080 dialogs that wrap onto a second row with
  real gems (`experiments/experiment_files/dual_row/`), closing todo item 2's
  capture/label gap.
- Fixed `label_gems.py` to cut per-row thumbnails on multi-row panel crops via
  `row_counting.geometry_from_crop` + `build_row_strips`; single-row strips keep
  the production path, and `commit` stores multi-row keys as `row:column`.
  187 tests pass.
- The row-aware counter is 3/3 exact on the new set under both the panel and
  fixed geometry providers (`dual_row_panel.json`, `dual_row_fixed.json`), so
  item 1 (production promotion) is unblocked.

## 2026-12-13 — Promoted row-aware counting into the production CLI

- Added `--row-aware`, `--auto-crop` and `--color-normalization none|pill-neutral`
  to `cube_counter.py`. `--row-aware` uses the fixed 1080p geometry provider;
  `--row-aware --auto-crop` uses panel detection; `--auto-crop` alone panel-crops
  for the single-row counter. The default path is unchanged.
- `count_gems` and `run_pipeline` take `row_aware`, `auto_crop` and
  `color_normalization`. Row-aware and auto-crop skip the pre-crop so a wrapped
  row is not clipped, and pill-neutral normalises only the colour detector's
  input while OCR reads the original pixels.
- The three validated modules are lazy-imported from
  `experiments/experiment_scripts/`; moving them into the production tree is the
  remaining packaging step.
- Validation: 201 tests pass; the 54-image unfiltered archive matches its
  ground-truth totals exactly under `--row-aware`; the 2048x921 phone pair is
  2/2 (`--auto-crop` and `--row-aware --auto-crop`); the dual-row set is 3/3
  under both providers.
