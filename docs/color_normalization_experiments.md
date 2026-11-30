# Color-normalization experiment log

The normalization candidate is experimental and is not used by
`cube_counter.py`. The runner's default remains no color correction.

## Accuracy method

Use `label_gems.py` to make a separate, human-verified answer key for each
dataset. Start with blank fields rather than OCR-prefilled values, inspect each
image, and flag screenshots whose crop or item layout is ambiguous. The labeler
records an inventory per image; the runner reports exact-image accuracy,
mismatched inventory labels, and total absolute quantity error.

Exact per-image inventory agreement is the primary measure. It is stricter and
more interpretable than the fraction of individual label fields that agree,
which can look high when most fields are correctly zero. Inventory totals do
not isolate OCR errors from missed or misclassified gems, so use the same OCR
settings in each paired run and inspect per-image mismatches. A future
per-tile ground-truth set would be needed for isolated gem-classification
accuracy.

A vision model or multimodal LLM can help draft labels or flag suspicious cases,
but should not be the accuracy oracle: its mistakes are not guaranteed to be
independent of the image color cast, and its outputs are not a stable answer
key. Human-verified labels keep the comparison reproducible.

## Local datasets

Both archives are extracted into ignored temporary folders and can be
re-created from `temp/test_input/`:

| Dataset | Images | Resolution |
|---|---:|---:|
| `Screenshots.7z` (filter-off control) | 54 | 1920×1080 |
| `Screenshot_yellow_filter.7z` | 55 | 1920×1080 |

Each dataset has its own label state and exported answer key. These files are
kept in `temp/` so they are not shipped with the counter. Do not remove them
until the labels have been exported or are no longer needed.

```bash
.venv/bin/python label_gems.py \
  temp/color_experiment_inputs/unfiltered \
  --state temp/color_experiment_labels/unfiltered.json
.venv/bin/python label_gems.py \
  temp/color_experiment_inputs/yellow_filter \
  --state temp/color_experiment_labels/yellow_filter.json

.venv/bin/python label_gems.py --state temp/color_experiment_labels/unfiltered.json \
  --export temp/color_experiment_labels/unfiltered_expected.json
.venv/bin/python label_gems.py --state temp/color_experiment_labels/yellow_filter.json \
  --export temp/color_experiment_labels/yellow_filter_expected.json
```

## Paired runs

Run the same dataset once without correction and once with the experimental
quantity-pill reference. The candidate samples bright pixels in the cropped
quantity-pill band, estimates their median BGR, then applies per-channel gains
to match the filter-off reference `[238, 233, 233]` before occupancy detection
and HSV gem thresholds. It reports the sampled BGR, gains, sample size, and
clipped-pixel percentage for each image. If no reliable pill reference is
found, the run fails for that image instead of silently falling back.

```bash
# Filter-off control
.venv/bin/python -m experiments.run_counter_experiments \
  --images temp/color_experiment_inputs/unfiltered \
  --expected temp/color_experiment_labels/unfiltered_expected.json \
  --color-normalization none \
  --output temp/experiments/unfiltered-before.json
.venv/bin/python -m experiments.run_counter_experiments \
  --images temp/color_experiment_inputs/unfiltered \
  --expected temp/color_experiment_labels/unfiltered_expected.json \
  --color-normalization pill-neutral \
  --output temp/experiments/unfiltered-pill-neutral.json

# Yellow-filter set
.venv/bin/python -m experiments.run_counter_experiments \
  --images temp/color_experiment_inputs/yellow_filter \
  --expected temp/color_experiment_labels/yellow_filter_expected.json \
  --color-normalization none \
  --output temp/experiments/yellow-before.json
.venv/bin/python -m experiments.run_counter_experiments \
  --images temp/color_experiment_inputs/yellow_filter \
  --expected temp/color_experiment_labels/yellow_filter_expected.json \
  --color-normalization pill-neutral \
  --output temp/experiments/yellow-pill-neutral.json
```

Each JSON report contains the exact options and per-image expected/actual
inventories, scores, and normalization diagnostics. Keep these full reports in
`temp/experiments/`; record the conclusions below in this Markdown file.

## Results

| Date | Dataset | Variant | Exact images | Mismatched labels | Absolute quantity error | Notes |
|---|---|---|---:|---:|---:|---|
| 2026-11-30 | Filter-off, 54 images | No correction | 51/54 (94.4%) | 5 | 1,650 | Baseline. |
| 2026-11-30 | Filter-off, 54 images | Pill-neutral | 51/54 (94.4%) | 5 | 1,650 | Inventories were identical to the no-correction run. |
| 2026-11-30 | Yellow filter, 55 images | No correction | 0/55 (0.0%) | 128 | 47,125 | Baseline. |
| 2026-11-30 | Yellow filter, 55 images | Pill-neutral | 54/55 (98.2%) | 1 | 50 | Missed 50 green-big gems in `Screenshot (133).png`; mean clipped pixels 6.98%, maximum 19.16%. |

On the filter-off controls, pill-neutral changed no inventories. On the
yellow-filter set, it improved exact-image accuracy from 0/55 to 54/55 and
reduced absolute quantity error from 47,125 to 50. All 55 images yielded a
reference sample, with reference BGR values ranging from `[126, 178, 232]` to
`[127, 179, 233]`. This is promising for this archive, but it contains only one
similar cast level and does not establish robustness across other filter
strengths or layouts. The remaining mismatch and clipped pixels still warrant
review before any production change.
