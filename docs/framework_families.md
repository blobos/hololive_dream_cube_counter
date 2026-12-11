# Framework families and gem-detection experiments

This document records the framework-family evidence for the project: which deep-learning
families were reviewed, how each was measured, and what the numbers say. It also records the
HSV bound provenance work, because the shipped colour bounds are hand-tuned constants and the
data now shows what the measured values actually are.

**Every number here is CPU-only.** `torch.cuda.is_available()` is `False` on this machine: torch
is a CUDA 13 build and the installed driver reports 12.4. All timings are wall-clock on CPU and
are load-dependent, so compare accuracy across rows and treat seconds as rough cost.

Companion documents:

- [Cube counter experiments](./cube_counter_experiments.md) — the chronological experiment log,
  HSV bound history, and the OCR chain.
- [Colour normalization experiments](./color_normalization_experiments.md) — the pill-referenced
  white balance that takes the colour-cast set from 0/55 to 55/55.
- [OCR engine matrix](../experiments/experiment_files/experiments/ocr_engine_matrix.md) — the
  engine x preprocessing accuracy and cost tables this document summarises.

## Summary

| Family | Instance | Gem colour+size | Quantity text | Verdict |
|---|---|---|---|---|
| Hand-written HSV masks + solidity | production `cube_counter` | 136/136 slots | — | Baseline. 54/54 exact inventories. |
| CNN + BiLSTM + CTC scene-text | EasyOCR (CRNN) | n/a (text only) | 136/136 | Ships in production. 0.045 s/img. |
| Fully convolutional / attention CTC | RapidOCR (PP-OCRv6) | n/a (text only) | 136/136 | Fastest at 0.038 s/img. No recurrence. |
| Generative document VLM | SmolDocling-256M (Idefics3) | n/a (text only) | 136/136 | 268× slower than EasyOCR for zero accuracy gain. |
| Dual-encoder contrastive VLM | CLIP ViT-B/32, zero-shot | 128/136 slots, 39/54 images | n/a | Works, but loses to hand-tuned HSV. |
| Pretrained semantic segmentation | FCN-ResNet50, DeepLabV3-MobileNetV3 | 2/189 and 72/189 masks | n/a | Wrong tool: COCO has no gem class. |

The four OCR-side engines are **not four families** either, and the details were checked against the
actual downloaded weights rather than assumed from the model names:

| Engine | Detector | Recogniser sequence model |
|---|---|---|
| EasyOCR | CRAFT (VGG16 backbone, `basenet.slice1-5`) | **bidirectional LSTM** (1024x256 `weight_ih_l0` + `_reverse`) |
| RapidOCR | DBNet (`PP-OCRv6_det_small`, conv-only) | **convolutional, no recurrence** (`PP-OCRv6_rec_small`: 57 Conv, 13 MatMul, 0 LSTM/GRU) |
| OnnxTR | DBNet (disabled here: recognition-only) | **CRNN** (`crnn_mobilenet_v3_small`) |
| SmolDocling | none | **generative Idefics3 VLM** |

So the honest count is **three** recogniser families, not four and not one:

1. **CNN + BiLSTM + CTC** — EasyOCR. The `SequenceModeling.1.rnn` keys with both `_l0` and
   `_l0_reverse` prove the recurrence.
2. **Fully convolutional / attention-based CTC** — RapidOCR's PP-OCRv6. Zero LSTM or GRU operators
   in the graph; sequence modelling happens through convolution and MatMul.
3. **Generative transformer VLM** — SmolDocling, an Idefics3 vision-encoder-to-language-model stack.

OnnxTR's CRNN is a fourth *implementation* but belongs to family 1 structurally (MobileNetV3
feature extractor + recurrent head), so it is grouped there rather than counted separately. CLIP and
the segmentation models add two families that act on the *gem tile* rather than the quantity text,
which is why they are the interesting comparison: they compete with the hand-written HSV detector,
not with EasyOCR.

## 1. HSV bound provenance

The shipped bounds in `cube_counter.get_tuned_gem_bounds()` are hand-tuned. The experiment log
already says the individual numeric changes are undocumented, and that red is defined on only the
high side of the hue wrap even though red genuinely wraps. Both points are now measured rather
than assumed.

`experiments/experiment_scripts/hsv_sampling.py` isolates the gem inside each labelled slot and
reports the per-class HSV distribution. Isolating the gem is the hard part and three naive
approaches fail, which is worth recording:

1. **A loose saturation threshold samples the background.** The pale UI backdrop and the level art
   behind the tile are both saturated enough to pass a low floor, dragging the measured hue and
   saturation toward the backdrop. The first attempt returned hue centres 20 apart for
   `yellow small` and `yellow big` and saturation floors near 54, i.e. it was measuring backdrops.
2. **Filling the gem contour includes the background.** A big gem is a concave four-point star, so
   filling its contour admits the background visible between the points.
3. **Only the gem's own pixels are not enough either.** A green gem and the green level behind the
   tile share a hue range and physically touch where the gem reaches the tile edge, so
   connected-component analysis merges them into one blob.

The working method is region growing from the tile centre: find the pale rounded tile, take the
seed hue from the most common hue of saturated pixels in a small central window, then keep the
connected component of hue-similar saturated pixels that contains the centre. Taking the pixel at
the exact centre is not enough on its own because glossy gems have a near-white specular highlight
that fails any saturation floor.

### Does the shipped bound contain its class?

Measured over 136 labelled slots.

| Label | Slots | Shipped hue/sat floor | Gem pixels the shipped bound captures |
|---|---|---|---|
| `blue big` | 10 | `[95, 120, 80]`–`[125, 255, 255]` | 67.9% |
| `blue small` | 10 | same | 66.7% |
| `green big` | 13 | `[60, 120, 80]`–`[95, 255, 255]` | 82.9% |
| `green small` | 54 | same | 88.4% |
| `red big` | 5 | `[160, 60, 80]`–`[179, 255, 255]` | 76.7% |
| `red small` | 5 | same | 72.8% |
| `yellow big` | 13 | `[18, 120, 100]`–`[38, 255, 255]` | 73.1% |
| `yellow small` | 26 | same | 51.4% |

**The shipped saturation floor of 120 discards 12–49% of every class's own gem pixels.** The
pipeline still reaches 54/54 because `MIN_SLOT_PCT = 5.0` and `MIN_COLOR_DOMINANCE = 2.1` are tuned
to the *remaining* pixels: a threshold that keeps a small fraction still separates colours when the
runner-up keeps less. This is a real coupling — the three constants are co-tuned, so changing the
colour bounds without re-checking the two thresholds will break detection. `yellow small` is the
worst case at 51%, and it is also the class CLIP most often confuses (see below), both consistent
with a bound that is clipping its own signal.

### What the data supports

Measured hue centres and 0.5th/99.5th percentile spreads, restricted to the gem blob. Saturation and
value floors are the measured 0.5th percentiles, which are much lower than the shipped 120 simply
because gem pixels include shaded facets and highlights.

| Label | Hue centre | Supported hue span | S floor | V floor |
|---|---|---|---|---|
| `blue big` | 108.3 | 86–144 | 10 | 219 |
| `blue small` | 107.6 | 93–127 | 50 | 215 |
| `green big` | 76.1 | 53–109 | 25 | 168 |
| `green small` | 81.2 | 71–97 | 32 | 157 |
| `red big` | 172.9 | **wraps** 173–179 + 0–31 | 3 | 239 |
| `red small` | 175.3 | **wraps** 175–179 + 0–8 | 34 | 239 |
| `yellow big` | 23.9 | 10–64 | 17 | 231 |
| `yellow small` | 34.3 | 20–45 | 67 | 202 |

Two findings:

- **Red genuinely crosses the hue wrap**, confirming the code comment that speculated about it.
  A single `[160, 60, 80]`–`[179, 255, 255]` band cannot represent it; the low-hue band the comment
  leaves commented out is required, not optional.
- **The S/V floors are far below 120/80.** The shipped bounds are not "the gem's colour range";
  they are a high-precision slice of it. That is a defensible design choice for *classification*
  (the required output is the dominant colour label, not a complete mask), but it should be
  described as such rather than as a colour measurement.

Reproduce with:

```
.venv/bin/python -m experiments.experiment_scripts.hsv_sampling
```

## 2. CLIP: zero-shot gem classification (dual-encoder contrastive family)

`experiments/experiment_scripts/clip_gems.py` classifies the gem tile with
`openai/clip-vit-base-patch32`, using template-ensembled prompts for the eight labels. This is the
only learned competitor to the HSV detector, and the only family in the review that is contrastive
rather than generative or CTC-based.

### Result

| Detector | Exact images | Slot labels correct | Absolute quantity error | Seconds |
|---|---|---|---|---|
| HSV colour + solidity (production) | 54/54 (100%) | 136/136 (100%) | 0 | — |
| CLIP zero-shot, `--clip-min-score 0.5` | 39/54 (72.2%) | 128/136 (94.1%) | 3175 | 24.8 |
| CLIP zero-shot, no rejection | 1/54 (1.9%) | 128/136 | 7544 | 33.7 |

### The open-set problem, and why it matters

CLIP classifies *at all* is the interesting part: 128/136 slot labels are correct with no training,
including all five `red big` and `red small` slots. The failures are concentrated in
`yellow small` → `yellow big` (8 of 26 wrong), which matches the HSV measurement showing
`yellow small` is the class whose bound clips the most signal.

What CLIP cannot do is say **"no gem"**. The orb sits in every dialog as an occupied slot with no
gem colour, and the HSV path rejects it implicitly through `MIN_COLOR_DOMINANCE` — the orb has no
dominant colour, so the dominance test drops it without ever naming the orb. CLIP has no equivalent:
a softmax over eight gem labels must put the orb *somewhere*, and `argmax` always returns one of the
eight. The first run predicted 177 labels where the ground truth has 136, inventing 41 gems made of
orbs.

Adding explicit negative prompts (three "no gem" / "empty tile" / "UI button" strings) fixed the
invented gems but did not produce a clean threshold:

| Threshold | Gems kept | Orbs kept (false positives) |
|---|---|---|
| 0.30 | 136/136 | 47/53 |
| 0.50 | 128/136 | 9/53 |
| 0.60 | 91/136 | 1/53 |
| 0.70 | 85/136 | 0/53 |

The gem and orb confidence distributions **overlap**: gem 1st percentile is 0.448 while the orb
*median* is 0.451. There is no threshold that keeps the gems and rejects the orbs, because a
softmax over nine text prompts does not measure "is this a gem" — it measures "which of these nine
prompts is closest", and the orb is simply near some gem prompts. This is the classic open-set
recognition failure, and separating it properly would need either a trained rejection head or a
calibrated background class, i.e. exactly the kind of task-specific module the project proposes
elsewhere rather than something a pretrained VLM gives for free.

**Verdict:** zero-shot CLIP is a genuine but losing alternative on this domain. It is 94% accurate
per slot and needs no hand tuning, but it needs an open-set mechanism the shipped pipeline already
has implicitly, and it is roughly 30× slower per image than the HSV path.

Reproduce with:

```
.venv/bin/python -m experiments.experiment_scripts.run_counter_experiments \
    --images experiments/experiment_files/cropped_output \
    --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json \
    --detector clip --clip-min-score 0.5
```

## 3. Pretrained segmentation vs the hand-written HSV masks

`experiments/experiment_scripts/run_segmentation_matrix.py` swaps the mask source and leaves the
downstream solidity sizing identical, so any disagreement is attributable to the mask alone.

| Model | Slots compared | Produced a usable mask | Size agrees with HSV | s/slot |
|---|---|---|---|---|
| `fcn_resnet50` | 189 | 2/189 (1.1%) | 2/189 (1.1%) | 0.057 |
| `deeplabv3_mobilenet_v3_large` | 189 | 72/189 (38.1%) | 41/189 (21.7%) | 0.018 |

### Why this is a null result, and why it is still worth reporting

The COCO-pretrained models were trained on 80 everyday object classes. A stylised gem icon on a
pale tile is not one of them, and the models say so: on a gem tile, `fcn_resnet50` assigns **99.8%
background probability**, with its strongest non-background class at 0.11. Across all 136 gem
slots the mean maximum non-background probability is 0.11 (FCN) and 0.39
(DeepLabV3-MobileNetV3), and 187 of 189 slots yield an empty mask under FCN.

DeepLabV3-MobileNetV3 is more willing to fire, producing a mask on 38% of slots, but only 22% of
its sizes agree with the HSV verdict — the mask is usually the tile or a speck rather than the gem,
because the model was never asked the right question.

**This is a fair comparison of the wrong hypothesis,** and the honest conclusion is that a
generic-pretrained segmenter is not a substitute for task-specific colour masks here. To be usable
it would need fine-tuning on gem masks, which is a training task this project does not have data
for (136 labelled slots, 5 examples each for the red classes). Reporting the null result is more
useful than omitting it: it establishes that the classical path is not merely cheaper but
*appropriate*, because the problem has a strong colour prior that general-purpose models do not
share.

The trade the measurement supports:

- **Learned segmenter:** pretrained prior knowledge, no hand tuning, but 18–57 ms per slot per
  model, a model download, no colour semantics (colour would still need a separate step), and no
  way to name a class it was not trained on.
- **HSV masks:** effectively free, no dependencies, gives colour *and* a mask in one step, but
  hand-tuned, and coupled to `MIN_SLOT_PCT` / `MIN_COLOR_DOMINANCE` so it needs recalibration per
  capture condition — which is the problem the pill-neutral white balance already addresses.

Reproduce with:

```
.venv/bin/python -m experiments.experiment_scripts.run_segmentation_matrix \
    --output experiments/experiment_files/experiments/segmentation_matrix.json
```

## 4. Class-balance caveat

No model is trained in this project, so class balance does not affect training. It does limit what
per-class claims can be made. Support across the 136 labelled slots:

| Label | Slots | | Label | Slots |
|---|---|---|---|---|
| `green small` | 54 | | `blue small` | 10 |
| `yellow small` | 26 | | `blue big` | 10 |
| `green big` | 13 | | `red big` | 5 |
| `yellow big` | 13 | | `red small` | 5 |

`green small` is 40% of the data and the two red classes have 5 examples each. **Aggregate results
(54/54 exact inventories, 136/136 slot texts) are unaffected**, because they pool all slots. But any
*per-class* accuracy percentage for `red small` or `red big` would rest on 5 samples and should not
be quoted as a rate. Report support counts alongside any per-class figure.

This applies to the CLIP confusion result above: `red big` 5/5 is reported as a count, not as
"100% accuracy", because 5/5 and 50/50 are not comparable evidence.

## Reproducing everything here

```
# HSV bound provenance
.venv/bin/python -m experiments.experiment_scripts.hsv_sampling

# CLIP zero-shot gem classification (writes clip-none.json)
.venv/bin/python -m experiments.experiment_scripts.run_counter_experiments \
    --detector clip --clip-min-score 0.5 \
    --images experiments/experiment_files/cropped_output \
    --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json \
    --output experiments/experiment_files/experiments/clip-none.json

# Pretrained segmentation vs HSV masks (writes segmentation_matrix.json)
.venv/bin/python -m experiments.experiment_scripts.run_segmentation_matrix \
    --output experiments/experiment_files/experiments/segmentation_matrix.json

# The OCR engine matrix (EasyOCR, RapidOCR, OnnxTR, SmolDocling)
.venv/bin/python -m experiments.experiment_scripts.ocr_engine_matrix

# Fast test suite (add -m "not slow" to skip the pretrained-model tests)
.venv/bin/python -m pytest tests -q
```

Recorded artifacts: `experiments/experiment_files/experiments/clip-none.json`,
`segmentation_matrix.json`, and the existing `ocr_engine_matrix.{json,md}`.

OnnxTR is retained in `ocr_engine_matrix.md` as recorded history but is not part of the current
comparison set. Its result files stay tracked so the earlier numbers remain checkable.