# Experiment-results prose outline

## Purpose

Turn the experimental record into a readable, research-style account of what was
tested, what changed, and what the results support. Use the existing experiment
reports as the evidence base; retain the comparison tables rather than
replacing them with unsupported visualizations or new values.

## Proposed structure

1. **System and evaluation setup** — introduce the screenshot-reading pipeline,
   baseline, datasets and cohorts, ground truth, metrics, and CPU-only timing
   constraint.
2. **Color-cast calibration** — explain the paired no-correction versus
   pill-neutral experiment, its exact-inventory results, and what the test does
   and does not establish.
3. **OCR engine and preprocessing comparisons** — narrate the unfiltered
   engine/preprocessing matrix and the cross-cohort inventory matrix, keeping
   slot-level OCR accuracy distinct from end-to-end inventory accuracy.
4. **Layout and geometry tests** — describe panel-relative cropping and
   pill-row-derived counting for phone and wrapped dialogs, including cohort
   counts and limits.
5. **Gem-detection alternatives** — compare the production HSV detector with
   zero-shot CLIP, then report pretrained semantic segmentation as a null
   result.
6. **Measured HSV-bound evidence** — explain the saturation-bound coupling and
   the measured red hue wrap as evidence about hand-tuned constants.
7. **Synthesis and limitations** — connect the findings to the self-calibrating,
   layout-invariant approach; distinguish observed results from interpretation,
   and identify remaining validation needs.

## Comparison tables to preserve

- Framework-family summary.
- OCR engine and preprocessing matrix.
- Four-cohort OCR inventory matrix.
- Color-normalization ablation and aggregate.
- Layout/cohort results where supported by the experiment logs.
- HSV versus CLIP detector comparison.
- Segmentation mask availability and size agreement across all 408 slots.
- HSV-bound measurements where they clarify the interpretation.

## Evidence and writing rules

- Write explanatory prose around the tables; do not make the report a table dump.
- Keep each denominator, support count, cohort condition, and metric explicit.
- Distinguish slot-level OCR text from end-to-end inventory scores.
- Label timings as CPU-only and machine-dependent; do not treat different
  benchmark procedures as directly comparable.
- Report null results and failures directly. Do not imply that generic
  segmentation succeeded or that CLIP solved open-set rejection.
- Use only values and claims supported by the linked experiment reports. Flag
  uncertainties instead of filling gaps with assumptions.

## Intended deliverable

A cohesive experiment-results chapter/report with a short summary, grouped
experiment narratives, the existing comparison tables, a synthesis, and brief
verification notes for unresolved evidence.
