# Gem segmentation experiments

This report covers pretrained semantic-segmentation models as alternatives to
the hand-written HSV gem masks. Quantity OCR results are in
[`ocr_experiments.md`](./ocr_experiments.md); the combined family comparison is
in [`framework_families.md`](./framework_families.md).

## Evaluation set and method

The comparison ran on four cohorts: 54 unfiltered screenshots, 54 deduplicated
yellow-filter screenshots, 2 phone captures, and 3 dual-row captures. The
unfiltered cohort has 189 occupied slots; the other cohorts have 180, 13, and
26 slots respectively. For each model, the runner substituted its mask for
the HSV mask and kept the downstream solidity-based size rule the same. A
usable mask means a non-empty learned mask for the slot; size agreement
compares the resulting small/big classification with the HSV pipeline.

## Results

| Cohort | Slots | Production HSV | FCN masks | FCN agrees | DeepLab masks | DeepLab agrees |
|---|---:|---:|---:|---:|---:|---:|
| Unfiltered | 189 | 189/189 (100%) | 2/189 (1.1%) | 2/189 (1.1%) | 72/189 (38.1%) | 41/189 (21.7%) |
| Yellow-filter | 180 | 180/180 (100%) | 7/180 (3.9%) | 3/180 (1.7%) | 41/180 (22.8%) | 11/180 (6.1%) |
| Phone | 13 | 13/13 (100%) | 2/13 (15.4%) | 1/13 (7.7%) | 1/13 (7.7%) | 1/13 (7.7%) |
| Dual-row | 26 | 26/26 (100%) | 0/26 (0%) | 0/26 (0%) | 2/26 (7.7%) | 0/26 (0%) |
| Aggregate | 408 | 408/408 (100%) | 11/408 (2.7%) | 6/408 (1.5%) | 116/408 (28.4%) | 53/408 (13.0%) |

The aggregate is a descriptive sum across these four cohorts; it does not
replace the per-cohort results. The HSV row is the production reference, so
its size agreement is not an independent candidate score. Timings are
CPU-only and machine-load dependent; see each JSON report for per-slot timing.
This mask comparison does not measure exact inventory accuracy; production
inventory ground-truth results are reported separately in the color-normalization
and layout experiments.

The COCO-pretrained models have no gem class. On a gem tile, FCN assigns 99.8%
probability to background; mean maximum non-background probability over the
136 gem slots is 0.11 for FCN and 0.39 for DeepLabV3. FCN returns an empty mask
on 187 of 189 slots. DeepLabV3 is more likely to produce a mask, but its mask
often covers a tile or a speck rather than the gem, and only 41 of 189 size
predictions agree with HSV.

This is a null result for generic pretrained segmentation, not evidence that
task-specific segmentation cannot work. Fine-tuning would require labelled gem
masks, which this project does not have. With the available data, HSV masks
remain the simpler fit because color is a strong prior and the same mask also
supports gem-color classification. In the alternate cohorts, the segmentation
comparison still measures mask availability and size agreement against HSV;
it does not score exact ground-truth gem masks.

## Failure cases

A failure is an image where at least one compared slot failed: the model
produced no mask, or its small/big size disagreed with the HSV baseline. Slots
without an HSV mask are skipped, not counted. Every learned-model image fails in
all four cohorts, while `production_hsv` has zero failures (113/113 correct).

| Model | Cohort | Failing images | Selected failure debug samples (agreement) |
|---|---|---:|---|
| `fcn_resnet50` | unfiltered | 54/54 | `Screenshot (243).png` (0/6); `Screenshot (252).png` (1/3) |
| `fcn_resnet50` | yellow_filter | 54/54 | `Screenshot (124).png` (0/6); `Screenshot (137).png` (1/4) |
| `fcn_resnet50` | phone | 2/2 | `phone_holodori_257.jpeg` (0/5); `phone_holodori_237.jpeg` (1/8) |
| `fcn_resnet50` | dual_row | 3/3 | `Screenshot (391).png` (0/9); `Screenshot (392).png` (0/8) |
| `deeplabv3_mobilenet_v3_large` | unfiltered | 54/54 | `Screenshot (243).png` (0/6); `Screenshot (282).png` (3/4) |
| `deeplabv3_mobilenet_v3_large` | yellow_filter | 54/54 | `Screenshot (129).png` (0/6); `Screenshot (172).png` (1/2) |
| `deeplabv3_mobilenet_v3_large` | phone | 2/2 | `phone_holodori_257.jpeg` (0/5); `phone_holodori_237.jpeg` (1/8) |
| `deeplabv3_mobilenet_v3_large` | dual_row | 3/3 | `Screenshot (391).png` (0/9); `Screenshot (392).png` (0/8) |

That is 226 failing model/image combinations across the two learned models. The
debug run puts every failure it draws under `<model>/<cohort>/fail/`, and its
generated `failures.md` lists the 16 selected failure visualizations plus all
226 failing image names. The same full names are in `manifest.json` under
`failure_images`. Add `--all-failures` to draw every failing image instead of
the two selected samples per model/cohort.

## Debug visualizations

The segmentation debug tool is separate from the OCR visualizations and the
compute profile. It reuses the matrix's models, adapters and crop/row geometry
unchanged, then draws the stages the matrix actually runs:

```bash
python -m experiments.experiment_scripts.debug_segmentation
```

For every model and cohort recorded in the four reports it writes two samples
under `experiments/experiment_files/debug_segmentation/<model>/<cohort>/fail/<sample>/`
(or `correct/<sample>/` for passing images): input/crop, HSV colour masks, model
output, postprocessed mask, detected regions, final labels, and an overlay, plus
an `08_contact_sheet.png`. It also writes a root `failures.md`. Row-aware
cohorts put one folder per processed row (`row0/`, `row1/`) under the sample and
add a combined `contact_sheet.png` at the sample level.

The selection policy is one recorded failure plus one correct sample when
available, otherwise two failures (worst and closest-to-correct) or two correct
samples. A sample is correct only when every compared slot produced a mask and
its learned size agrees with HSV. The recorded reports contain no fully-correct
image for either learned model in any cohort, so those visualizations are two
failures; `production_hsv` is all correct. The manifest under
`experiments/experiment_files/debug_segmentation/manifest.json` records the
chosen samples, their category and slot counts, the recorded input processing,
every failure image name, and every output path. Pass `--all-failures` to draw
every failing image.

## Reproduce

The per-slot result JSONs preserve source image, row, and failure details:

- [Unfiltered](../experiments/experiment_files/experiments/segmentation_matrix.json)
- [Yellow-filter](../experiments/experiment_files/experiments/segmentation_matrix_yellow.json)
- [Phone](../experiments/experiment_files/experiments/segmentation_matrix_phone.json)
- [Dual-row](../experiments/experiment_files/experiments/segmentation_matrix_dual_row.json)

To regenerate the unfiltered report:

```bash
python -m experiments.experiment_scripts.run_segmentation_matrix \
  --images experiments/experiment_files/cropped_output \
  --output experiments/experiment_files/experiments/segmentation_matrix.json
```

The runner needs `torchvision` and downloads pretrained weights on first use.
Timings are CPU-only and machine-load dependent; the recorded hardware note is
in the JSON report.
