# 5 Experiments and results

## 5.1 What the scores measure

The chapter asks whether measuring what Section 4 substitutes for constants recovers the accuracy the
baseline's assumptions discard, and how far residual error belongs to the reader rather than the
detector. The counter is the baseline of Section 3.4, with row-aware counting, panel-relative
cropping, and pill-referenced white balance as optional modes, scored against human-verified
per-image labels. The *exact inventory score* is reported as the share of images whose predicted
inventory equals ground truth, and the *slot-text score* as the string read from one pill, each as
Section 2.1 defines it; mismatched labels and absolute quantity error are the secondary measures.

Evidence comes from 54 unfiltered 1920×1080 captures, 54 deduplicated yellow-filter captures, two
phone captures, and three dual-row captures, each under its own configuration, so aggregates are
descriptive rather than controlled. Only the unfiltered cohort carries slot-text labels, so readers
are scored by slot-text score there and by exact inventory score elsewhere. Timings are CPU-only.

Figures 17 and 17b show the labeling tool.

![A labeling window showing six cube slots with quantity pills, a second row of 540, 50 and an orb at 281, and a form mapping each cube color and size to an entered value](figures/fig05-gem-ground-truth-labeller.png)

*Figure 17. The labeling tool records each slot, the orb on a wrapped second row, and a value per cube color and size.*

![The same labeling window with slots addressed r0c0 to r0c5, r1c0 and r1c1, and all eight cube fields filled with matching icon thumbnails](figures/fig05b-gem-labeller-row-addressing.png)

*Figure 17b. The same labeling tool row-addressed, with r0c0–r0c5 and r1c0–r1c1 and all eight cube fields filled.*

## 5.2 Color cast breaks detection, and the pill band repairs it

How much accuracy does one display filter destroy, and can a surface already in the scene recover it?
This ablation compares the white balance of Section 4.2 with an otherwise identical pipeline across two
1080p cohorts.

| Variant | Filter-off control | Yellow-filter set | Aggregate |
|---|---:|---:|---:|
| No correction | 54/54 | 0/54 | 54/108 |
| Pill-neutral | 54/54 | 54/54 | 108/108 |

The cast alone accounts for the whole gap: no filtered capture reaches its ground truth uncorrected,
yet the damage is graded, with 127 inventory entries mislabeled and 47,105 absolute quantity error,
all of which correction removes. The filter-off control is unchanged either way, so correction costs
nothing where no cast exists, and the 108-image total counts only the disjoint filter-off and
yellow-filter sets. The screenshot therefore carries a pale reference measurable at inference time, so
the repair needs no external chart. Clipping can still shift pixel ratios, so robustness beyond these
cohorts is untested.

## 5.3 Reader choice is a runtime decision, not an accuracy one

Does the choice of OCR engine change accuracy, or only cost? On the unfiltered cohort, the only set with
slot-text labels, three of the four readers tie at every slot and only OnnxTR separates from them.

| Engine | Current exact inventory score | Tight exact inventory score | Current slot-text score | Tight slot-text score |
|---|---:|---:|---:|---:|
| EasyOCR | 54/54 | 54/54 | 136/136 | 136/136 |
| RapidOCR | 54/54 | 54/54 | 136/136 | 136/136 |
| OnnxTR | 37/54 | 53/54 | 116/136 | 135/136 |
| SmolDocling | 54/54 | 54/54 | 136/136 | 136/136 |

Accuracy therefore barely discriminates among readers, and the comparison resolves into runtime: tight
preprocessing, which isolates the printed ink inside each pill before resizing, cuts RapidOCR from 83.4
seconds to 2.05 seconds without changing a score. OnnxTR's remaining error reads `1.1K` as `11K`, which
a slot-text score reveals and an exact inventory score would conceal.

Figures 13 and 14 put two readers on the same yellow-filtered crops. EasyOCR (Figure 13) reads every
quantity correctly, including `4.1K` and `1K`, while OnnxTR (Figure 14) returns `41K` and `CK`.

![EasyOCR reading a yellow-filtered dialog](figures/fig13-ocr-easyocr.png)

*Figure 13. The EasyOCR contact sheet for a yellow-filtered dialog, from the crop and slot grid
through the HSV masks and occupancy signals to the OCR text and parsed quantity. Every pill is
read as printed, including the decimal values.*

![OnnxTR reading the same yellow-filtered dialog](figures/fig14-ocr-onnxtr.png)

*Figure 14. OnnxTR on the same dialog and the same crops as Figure 13. The recognition step drops
the decimal point in `4.1K`, reading it as `41K`, and returns `CK` where the pill says `1K`, which
illustrates how a reader's error survives an identical upstream pipeline.*

Across cohorts the same ordering holds. These entries are exact inventory scores, not slot-text scores.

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

The aggregate favors EasyOCR and tight-preprocessed RapidOCR, but it mixes cohort-specific settings, and
its CPU profile samples only two images per cohort.

| Family | Evaluated instance | Recorded result |
|---|---|---|
| CNN + BiLSTM + CTC scene text | EasyOCR (CRAFT detector + CRNN) | 136/136 quantities; 0.045 s/image |
| Fully convolutional / attention CTC | RapidOCR (PP-OCRv6) | 136/136 quantities; 0.038 s/image |
| Generative document VLM | SmolDocling-256M (Idefics3) | 136/136 quantities; about 12 s/image |
| Dual-encoder contrastive VLM | CLIP ViT-B/32, zero-shot | 128/136 cube labels; 39/54 exact inventory score |
| Pretrained semantic segmentation | FCN-ResNet50; DeepLabV3-MobileNetV3 | 2/189 and 72/189 usable masks, respectively |

SmolDocling is about 268 times slower than EasyOCR without an accuracy gain, so the largest model buys
nothing on this input, and these CPU timings are benchmark measurements rather than deployment profiles.

## 5.4 Measured geometry covers wrapped dialogs and phone captures

Does measuring geometry, as Sections 4.3 and 4.4 propose, recover the dialogs the fixed crop and the
single-row assumption lose? Row-aware counting matches all 54 unfiltered images exactly, including a
wrapped dialog whose orb sits on a second row, and panel-relative cropping takes the phone pair to
2/2 at a resolution and aspect ratio the 1080p constants never covered. The gains are bounded: pill
selection can include a similarly sized capsule, and row-aware counting alone scores 0/54 on the
yellow set.

## 5.5 Learned detectors lose to the hand-written rule

Two pretrained candidates could replace the hand-written detector, one naming and one marking what it
finds.

### 5.5.1 Open-set rejection defeats CLIP

Would a learned classifier with no hand-written rule label cubes better than the HSV mask? At a
0.5 minimum score, zero-shot CLIP labels 128 of 136 cube slots yet converts them to only 39/54 exact
inventory scores, without project-specific training and below the baseline.

| Detector | Exact inventory score | Correct slot labels | Absolute quantity error | Time |
|---|---:|---:|---:|---:|
| HSV color + solidity (production) | 54/54 | 136/136 | 0 | — |
| CLIP zero-shot, minimum score 0.5 | 39/54 | 128/136 | 3,175 | 24.8 s |
| CLIP zero-shot, no rejection | 1/54 | 128/136 | 7,544 | 33.7 s |

Open-set rejection is the difficulty. An orb is not one of the eight cube labels, yet a softmax over cube
prompts must assign it to one, so CLIP predicted 177 labels where ground truth held 136, inventing 41
cubes from orbs. Negative prompts gave no clean threshold, since the cube first percentile (0.448) and
orb median (0.451) overlap, so strong slot classification cannot become a strong inventory result.

### 5.5.2 COCO segmentation has no cube class

Would a pretrained segmentation model supply a better mask for the solidity rule to read size from?
Neither model has a cube class, so both give poor masks and poor size agreement.

| Cohort | Slots | HSV reference | FCN masks | FCN size agreement | DeepLab masks | DeepLab size agreement |
|---|---:|---:|---:|---:|---:|---:|
| Unfiltered | 189 | 189/189 | 2/189 (1.1%) | 2/189 (1.1%) | 72/189 (38.1%) | 41/189 (21.7%) |
| Yellow-filter | 180 | 180/180 | 7/180 (3.9%) | 3/180 (1.7%) | 41/180 (22.8%) | 11/180 (6.1%) |
| Phone | 13 | 13/13 | 2/13 (15.4%) | 1/13 (7.7%) | 1/13 (7.7%) | 1/13 (7.7%) |
| Dual-row | 26 | 26/26 | 0/26 (0%) | 0/26 (0%) | 2/26 (7.7%) | 0/26 (0%) |
| Aggregate | 408 | 408/408 | 11/408 (2.7%) | 6/408 (1.5%) | 116/408 (28.4%) | 53/408 (13.0%) |

The cause shows in the probabilities: FCN assigns 99.8% background probability to a cube tile, and
DeepLab marks the tile more often than the cube. The HSV column is the production reference, not an
independent score, so the table shows the failure's shape, not a ranking. Figures 15 and 16 isolate it
on one matched screenshot.

![FCN-ResNet50 producing no usable cube mask on a dialog](figures/fig15-segmentation-fcn-fail.png)

*Figure 15. FCN-ResNet50 on one unfiltered dialog. No slot receives a usable cube mask, so the
downstream size rule is never reached and every slot reports no label. The failure is structural:
COCO pretraining provides no cube class.*

![The HSV mask on the same dialog](figures/fig16-segmentation-hsv-correct.png)

*Figure 16. The hand-written HSV detector on the same dialog as Figure 15. Each cube is outlined and
assigned a small or big label, which shows that the failure in Figure 15 lies in the model's mask
rather than in the screenshot or the size rule.*

## 5.6 What the hand-tuned bounds cost

The surviving detector is still hand-tuned, and measurement shows the cost. Against 136 labeled slots,
the shipped saturation floor of 120 retains only 51–88% of each class's cube pixels, and detection
survives that loss only because its slot-percentage and color-dominance thresholds are co-tuned to the
weakened signal. Red also crosses OpenCV's hue wrap point, spanning 173–179 and 0–31, so one band cannot
represent it. Each red class holds only five labeled examples, so these counts are not per-class
accuracy rates.

Together the evidence favors measurement: it repairs what the assumptions discard, most where a cast
breaks color, and no pretrained model supplies the reference the scene already contains. What these
cohorts cannot show is in Section 6.2.
