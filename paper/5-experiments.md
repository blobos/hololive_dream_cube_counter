# 5 Experiments and results

## Summary

Accuracy depends on more than the choice of OCR engine. On the unfiltered 1920×1080 set the production
pipeline matches all 54 inventories, but a yellow cast breaks it: without correction none of 54 unique
filtered screenshots matches its ground truth, and the pale pill as an in-scene reference restores all
54. Pill-derived row geometry and panel-relative cropping extend the counter to wrapped dialogs and
phone captures.

## System and evaluation

The production counter is the baseline of Section 3.4, with row-aware counting, panel cropping, and
pill-neutral color normalization as optional modes (see the [baseline
configuration](../README.md) and [experiment history](./cube_counter_experiments.md)). Evaluation uses
human-verified, per-image inventory labels: exact inventory accuracy is the proportion of images whose
predicted inventory equals ground truth, and reports also track mismatched labels and absolute quantity
error. Only the unfiltered set has slot-text labels. Figures 17 and 17b show the labeling tool.

![A labeling window titled Gem ground truth, showing six gem slots with quantity pills, a second row of 540, 50 and an orb at 281, and a form mapping each gem color and size to an entered value](figures/fig05-gem-ground-truth-labeller.png)

*Figure 17. The labeler records each slot, the orb on a wrapped second row, and a value per gem color and size.*

![The same labeling window with slots addressed r0c0 to r0c5, r1c0 and r1c1, and all eight gem fields filled with matching icon thumbnails](figures/fig05b-gem-labeller-row-addressing.png)

*Figure 17b. The same labeler row-addressed, with r0c0–r0c5 and r1c0–r1c1 and all eight gem fields filled.*

In the cross-cohort matrix below, yellow-filter runs use pill-neutral normalization, phone runs use
panel crops, and dual-row runs use fixed crops with row-aware counting, so aggregates are descriptive
rather than a controlled comparison. Timings are CPU-only. See the
[OCR evaluation notes](./ocr_experiments.md) and [framework-family overview](./framework_families.md).

## Color-cast calibration

The clearest ablation asks whether the pill can serve as a reference for correcting a color cast
before the gem-color bounds are applied, using the calibration of Section 4.2.

| Variant | Filter-off control | Yellow-filter set | Aggregate |
|---|---:|---:|---:|
| No correction | 54/54 | 0/54 | 54/108 |
| Pill-neutral | 54/54 | 54/54 | 108/108 |

On the deduplicated yellow-filter set, no correction produced 127 mismatched inventory labels and
47,105 absolute quantity error; pill-neutral correction removed both, with all 54 inventories matching
and the paired filter-off control unchanged at 54/54. The combined 108-image total contains only the
disjoint filter-off and yellow-filter sets, excluding overlapping fixtures and separate layout captures.

The screenshot therefore carries a pale reference measurable at inference time, though clipping can
change pixel color ratios, so robustness beyond these cohorts is untested. See
[color-normalization experiments](./color_normalization_experiments.md).

## OCR engines and preprocessing

On the unfiltered set EasyOCR, RapidOCR, and SmolDocling read all 136 labeled slots correctly under
both preprocessors, though SmolDocling is far slower, while OnnxTR improves with the tight crop but
retains an error. The comparison is therefore about runtime, not reader sophistication.

| Engine | Current inventory | Tight inventory | Current slot text | Tight slot text |
|---|---:|---:|---:|---:|
| EasyOCR | 54/54 | 54/54 | 136/136 | 136/136 |
| RapidOCR | 54/54 | 54/54 | 136/136 | 136/136 |
| OnnxTR | 37/54 | 53/54 | 116/136 | 135/136 |
| SmolDocling | 54/54 | 54/54 | 136/136 | 136/136 |

Tight preprocessing isolates the printed ink within each pill before resizing. It cuts RapidOCR's total
run time from 83.4 seconds to 2.05 seconds, while OnnxTR's remaining error reads `1.1K` as `11K`, which
a slot-level score reveals and an inventory score would conceal.

Figures 13 and 14 apply two readers to the same yellow-filtered crops. EasyOCR (Figure 13) reads every
quantity correctly, including `4.1K` and `1K`, while OnnxTR (Figure 14) returns `41K` for `4.1K` and
`CK` for `1K`.

![EasyOCR reading a yellow-filtered dialog](figures/fig13-ocr-easyocr.png)

*Figure 13. The EasyOCR contact sheet for a yellow-filtered dialog, from the crop and slot grid
through the color masks and occupancy signals to the OCR text and parsed quantity. Every pill is
read as printed, including the decimal values.*

![OnnxTR reading the same yellow-filtered dialog](figures/fig14-ocr-onnxtr.png)

*Figure 14. OnnxTR on the same dialog and the same crops as Figure 13. The recognition step drops
the decimal point in `4.1K`, reading it as `41K`, and returns `CK` where the pill says `1K`, which
illustrates how a reader's error survives an identical upstream pipeline.*

The broader matrix tests multiple capture cohorts; its entries are exact image inventories, not
OCR-text scores, since only the unfiltered cohort has slot-level labels.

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

The aggregate favors EasyOCR and tight-preprocessed RapidOCR but combines cohort-specific settings, and
the sampled CPU profile includes initialization and two images per cohort, so its timings are not
substitutes for the headline figures (see [OCR experiments](./ocr_experiments.md)). The family
comparison measures families rather than packages.

| Family | Evaluated instance | Recorded result |
|---|---|---|
| CNN + BiLSTM + CTC scene text | EasyOCR (CRAFT detector + CRNN) | 136/136 quantities; 0.045 s/image |
| Fully convolutional / attention CTC | RapidOCR (PP-OCRv6) | 136/136 quantities; 0.038 s/image |
| Generative document VLM | SmolDocling-256M (Idefics3) | 136/136 quantities; about 12 s/image |
| Dual-encoder contrastive VLM | CLIP ViT-B/32, zero-shot | 128/136 gem labels; 39/54 exact inventories |
| Pretrained semantic segmentation | FCN-ResNet50; DeepLabV3-MobileNetV3 | 2/189 and 72/189 usable masks, respectively |

SmolDocling is about 268 times slower than EasyOCR without an accuracy gain, and these CPU timings
depend on the benchmark setup rather than replacing the separate runtime profiles.

## Layout and geometry

The fixed crop and single-row assumption are tested against the variations of Sections 4.3 and 4.4.
Row-aware counting matches all 54 unfiltered inventories, including a wrapped dialog whose orb sits on
a second row, and the phone pair scores 2/2 with panel cropping. The assumptions can therefore be
relaxed for the recorded examples, not for every layout: pill selection can include a similarly sized
capsule, and row-aware counting alone scored 0/54 on the yellow set, which still needs color
normalization. See the [experiment log](./cube_counter_experiments.md).

## Gem-detection alternatives

### Zero-shot CLIP

CLIP offers a learned alternative to the hand-written HSV detector. With a 0.5 minimum score it labels
128 of 136 gem slots and obtains 39/54 exact inventories without project-specific training, below the
HSV baseline.

| Detector | Exact inventories | Correct slot labels | Absolute quantity error | Time |
|---|---:|---:|---:|---:|
| HSV color + solidity (production) | 54/54 | 136/136 | 0 | — |
| CLIP zero-shot, minimum score 0.5 | 39/54 | 128/136 | 3,175 | 24.8 s |
| CLIP zero-shot, no rejection | 1/54 | 128/136 | 7,544 | 33.7 s |

The main difficulty is open-set rejection. An orb is not one of the eight gem labels, yet a softmax
over gem prompts must assign it to one, so the initial run predicted 177 labels where ground truth
held 136, inventing 41 gems from orbs. Negative prompts gave no clean threshold, since the gem first
percentile (0.448) and orb median (0.451) overlap, which is why CLIP's strong slot classification never
becomes an equally strong inventory result. See the
[framework-family report](./framework_families.md).

### Pretrained semantic segmentation

The segmentation experiment replaces the HSV mask with a COCO-pretrained model's mask while keeping
the solidity size rule. Neither model has a gem class, so both give poor masks and size agreement.

| Cohort | Slots | HSV reference | FCN masks | FCN size agreement | DeepLab masks | DeepLab size agreement |
|---|---:|---:|---:|---:|---:|---:|
| Unfiltered | 189 | 189/189 | 2/189 (1.1%) | 2/189 (1.1%) | 72/189 (38.1%) | 41/189 (21.7%) |
| Yellow-filter | 180 | 180/180 | 7/180 (3.9%) | 3/180 (1.7%) | 41/180 (22.8%) | 11/180 (6.1%) |
| Phone | 13 | 13/13 | 2/13 (15.4%) | 1/13 (7.7%) | 1/13 (7.7%) | 1/13 (7.7%) |
| Dual-row | 26 | 26/26 | 0/26 (0%) | 0/26 (0%) | 2/26 (7.7%) | 0/26 (0%) |
| Aggregate | 408 | 408/408 | 11/408 (2.7%) | 6/408 (1.5%) | 116/408 (28.4%) | 53/408 (13.0%) |

FCN assigns 99.8% background probability to a gem tile, and DeepLab more often marks the tile than the
gem; the HSV values here are the production reference, not an independent score. Figures 15 and 16
isolate the cause on one matched screenshot. See the
[segmentation report](./segmentation_experiments.md).

![FCN-ResNet50 producing no usable gem mask on a dialog](figures/fig15-segmentation-fcn-fail.png)

*Figure 15. FCN-ResNet50 on one unfiltered dialog. No slot receives a usable gem mask, so the
downstream size rule is never reached and every slot reports no label. The failure is structural:
COCO pretraining provides no gem class.*

![The HSV mask on the same dialog](figures/fig16-segmentation-hsv-correct.png)

*Figure 16. The hand-written HSV detector on the same dialog as Figure 15. Each gem is outlined and
assigned a small or big label, which shows that the failure in Figure 15 lies in the model's mask
rather than in the screenshot or the size rule.*

## What HSV-bound measurements reveal

The shipped HSV bounds are hand-tuned constants. Against 136 labeled slots, the saturation floor of
120 retains only 51–88% of each class's gem pixels, which detection survives only through its co-tuned
slot-percentage and color-dominance thresholds.

Red also crosses OpenCV's hue wrap point, spanning 173–179 and 0–31, so two red bands are required.
Per-class supports and hue spans are in the [framework-family overview](./framework_families.md); each
red class has only five labeled examples, so these counts are not precise per-class accuracy rates.

## Synthesis and remaining limits

Taken together, the results favor adapting the pipeline to measured input evidence over replacing every
hand-built component with a pretrained model, and the strongest result is the yellow-filter ablation:
exact inventories increase from 0/54 to 54/54 on the deduplicated set. The evidence has clear
boundaries, set out in Section 6.2.

## Source reports

- [Framework families and HSV-bound measurements](./framework_families.md)
- [OCR engine experiments](./ocr_experiments.md)
- [Segmentation experiments](./segmentation_experiments.md)
- [Color-normalization experiments](./color_normalization_experiments.md)
- [Cube-counter experiment history](./cube_counter_experiments.md)
