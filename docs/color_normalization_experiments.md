# Color-normalization experiment log

Pill-neutral normalization is available through
`--color-normalization pill-neutral`, but remains disabled by default.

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

The archives are extracted under `experiments/experiment_files/` and can be
re-created from the ignored `experiments/experiment_files/test_input/`:

| Dataset | Images | Resolution |
|---|---:|---:|
| `Screenshots.7z` (filter-off control) | 54 | 1920×1080 |
| `Screenshot_yellow_filter.7z` | 55 archived; 54 in the deduplicated working set | 1920×1080 |

Screenshots 177 and 178 share the same inventory label; the working set and
ground truth omit 178. The original archive is retained unchanged.

Each dataset has its own label state and exported ground-truth file. The image
and archive directories are ignored; the compact labels and experiment reports
are tracked separately. If you edit an exported ground-truth value directly,
make the same correction in its label-state file so a later export won't undo it.

```bash
.venv/bin/python label_gems.py \
  experiments/experiment_files/color_experiment_inputs/unfiltered \
  --state experiments/experiment_files/color_experiment_labels/unfiltered.json
.venv/bin/python label_gems.py \
  experiments/experiment_files/color_experiment_inputs/yellow_filter \
  --state experiments/experiment_files/color_experiment_labels/yellow_filter.json

.venv/bin/python label_gems.py --state experiments/experiment_files/color_experiment_labels/unfiltered.json \
  --export experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json
.venv/bin/python label_gems.py --state experiments/experiment_files/color_experiment_labels/yellow_filter.json \
  --export experiments/experiment_files/color_experiment_labels/yellow_filter_ground_truth.json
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
.venv/bin/python -m experiments.experiment_scripts.run_counter_experiments \
  --images experiments/experiment_files/color_experiment_inputs/unfiltered \
  --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json \
  --color-normalization none \
  --output experiments/experiment_files/experiments/unfiltered-before.json
.venv/bin/python -m experiments.experiment_scripts.run_counter_experiments \
  --images experiments/experiment_files/color_experiment_inputs/unfiltered \
  --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json \
  --color-normalization pill-neutral \
  --output experiments/experiment_files/experiments/unfiltered-pill-neutral.json

# Yellow-filter set
.venv/bin/python -m experiments.experiment_scripts.run_counter_experiments \
  --images experiments/experiment_files/color_experiment_inputs/yellow_filter \
  --ground-truth experiments/experiment_files/color_experiment_labels/yellow_filter_ground_truth.json \
  --color-normalization none \
  --output experiments/experiment_files/experiments/yellow-before.json
.venv/bin/python -m experiments.experiment_scripts.run_counter_experiments \
  --images experiments/experiment_files/color_experiment_inputs/yellow_filter \
  --ground-truth experiments/experiment_files/color_experiment_labels/yellow_filter_ground_truth.json \
  --color-normalization pill-neutral \
  --output experiments/experiment_files/experiments/yellow-pill-neutral.json
```

Each JSON report contains the exact options and per-image `ground_truth` and
`prediction` inventories, scores, and normalization diagnostics. Keep the full
reports in `experiments/experiment_files/experiments/`; record the conclusions
below in this Markdown file.

## Debugging individual screenshots

`debug_one.py` creates stage images and a contact sheet under `debug_one/`.
Use it to trace a mismatch from the crop through color masks, slot detection,
and OCR:

```bash
# Inspect the unfiltered prediction for Screenshot 243
.venv/bin/python debug_one.py \
  "experiments/experiment_files/color_experiment_inputs/unfiltered/Screenshot (243).png" \
  --out debug_one/unfiltered-243

# Inspect Screenshot 133 after pill-neutral correction
.venv/bin/python debug_one.py \
  "experiments/experiment_files/color_experiment_inputs/yellow_filter/Screenshot (133).png" \
  --color-normalization pill-neutral \
  --out debug_one/yellow-pill-neutral-133
```

The second command applies the same experimental pill-band normalization as
the runner. Its `00_normalization.png` compares the original and corrected crop
with clipped pixels highlighted red; the remaining stages show detection and
OCR on the corrected crop. The terminal output includes the sampled reference,
gains, and clipped-pixel percentage. `debug_one/` is git-ignored.

## Results

The first four runs below predate the orb-detection fix. In particular,
`Screenshot (133).png` was not losing its green-big quantity to OCR: the old
counter discarded the final occupied slot as the orb before OCR ran. The
post-fix runs below include every occupied slot and reject mixed-color orb
tiles by color-mask dominance.

| Date | Dataset | Variant | Exact images | Mismatched labels | Absolute quantity error | Notes |
|---|---|---|---:|---:|---:|---|
| 2026-11-30 | Filter-off, 54 images | No correction, pre-fix | 53/54 (98.1%) | 1 | 100 | Screenshot 243's final red-big slot was discarded by the last-occupied-is-orb assumption. |
| 2026-11-30 | Filter-off, 54 images | Pill-neutral, pre-fix | 53/54 (98.1%) | 1 | 100 | Inventories were identical to the no-correction run. |
| 2026-11-30 | Yellow filter, 55 images | No correction, pre-fix | 0/55 (0.0%) | 128 | 47,125 | Baseline before orb handling changed. |
| 2026-11-30 | Yellow filter, 55 images | Pill-neutral, pre-fix | 54/55 (98.2%) | 1 | 50 | The only mismatch, Screenshot 133, was its final green-big slot being discarded before OCR. |
| 2026-11-30 | Filter-off, 54 images | No correction, after orb fix | 54/54 (100.0%) | 0 | 0 | All inventories match ground truth, including Screenshot 243's final red-big quantity of 100. |
| 2026-11-30 | Yellow filter, 55 images | Pill-neutral, after orb fix | 55/55 (100.0%) | 0 | 0 | Screenshot 133 now predicts green big = 50; OCR reads `50`. |
| 2026-12-13 | Yellow filter, 54 unique images | No correction, after duplicate removal | 0/54 (0.0%) | 127 | 47,105 | Full per-image records: `yellow-before-dedup.json`. |
| 2026-12-13 | Yellow filter, 54 unique images | Pill-neutral, after duplicate removal | 54/54 (100.0%) | 0 | 0 | Full per-image records: `yellow-pill-neutral-dedup.json`. |
| 2026-12-13 | Filter-off, 54 images | Pill-neutral, after orb fix | 54/54 (100.0%) | 0 | 0 | Full per-image records: `unfiltered-pill-neutral-orb-fix.json`. |

The 55-image results above are the original runs. Screenshots 177 and 178 have
the same inventory label; 178 has since been removed from the yellow-filter
working set. The current comparison uses 54 unique yellow-filter images.

| Variant | Filter-off | Yellow filter | Aggregate |
|---|---:|---:|---:|
| No correction | 54/54 | 0/54 | 54/108 |
| Pill-neutral | 54/54 | 54/54 | 108/108 |

The aggregate combines only the two disjoint 54-image evaluation sets; it does
not include the overlapping 8-image sample fixture or the separate layout
captures. Per-image result and failure records:

- Filter-off, no correction:
  [`unfiltered-after-orb-fix.json`](../experiments/experiment_files/experiments/unfiltered-after-orb-fix.json).
- Filter-off, pill-neutral:
  [`unfiltered-pill-neutral-orb-fix.json`](../experiments/experiment_files/experiments/unfiltered-pill-neutral-orb-fix.json).
- Yellow filter, no correction:
  [`yellow-before-dedup.json`](../experiments/experiment_files/experiments/yellow-before-dedup.json).
- Yellow filter, pill-neutral:
  [`yellow-pill-neutral-dedup.json`](../experiments/experiment_files/experiments/yellow-pill-neutral-dedup.json).

For Screenshot 133, pill-neutral sampled BGR `[127, 179, 232]` and used gains
`[1.874, 1.302, 1.004]`. The reported 8.389% is the share of pixels where at
least one scaled channel exceeded 255 before it was clamped to 255. In
`00_normalization.png`, those pixels are overlaid in red to visualize clipping;
the correction does not turn blue pixels red. Per-channel clipping can still
distort some pixel colors by changing channel ratios, so it remains relevant
to assess separately. It did not cause Screenshot 133's old missing quantity:
the post-fix debug run detects the final green-big tile and OCRs `50`.

All 54 unique yellow-filter images supplied a reference sample in the rerun.
The updated results match both provided 1080p datasets, but they do not
establish robustness across other filter strengths or responsive layouts.
