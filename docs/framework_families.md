# Framework-family overview and gem-detection experiments

This document summarizes the framework-family evidence and gem-detection experiments. The
standalone [OCR experiments](./ocr_experiments.md) and
[segmentation experiments](./segmentation_experiments.md) contain the detailed methods and
results. This page also records HSV bound provenance, because the shipped colour bounds are
hand-tuned constants and the data shows what the measured values actually are.

**Every number here is CPU-only.** `torch.cuda.is_available()` is `False` on this machine: torch
is a CUDA 13 build and the installed driver reports 12.4. All timings are wall-clock on CPU and
are load-dependent, so compare accuracy across rows and treat seconds as rough cost.

Companion documents:

- [OCR experiments](./ocr_experiments.md) — engine/preprocessing matrix, per-slot scoring, and
  recognizer family evidence.
- [Segmentation experiments](./segmentation_experiments.md) — pretrained masks versus the
  hand-written HSV masks.
- [Cube counter experiments](./cube_counter_experiments.md) — chronological notebook analysis,
  HSV bound history, and the historical OCR chain.
- [Colour normalization experiments](./color_normalization_experiments.md) — the pill-referenced
  white balance that takes the deduplicated colour-cast set from 0/54 to 54/54.

The headline family table below uses the labelled unfiltered benchmark. Separate
OCR ablations now cover all four supported cohorts (113 images total), while
the segmentation comparison covers 408 slots across those cohorts. Alternate
OCR cohorts have inventory labels but no per-slot OCR text labels; detailed
results and failure records are linked from the standalone reports.

## Summary

| Family | Instance | Gem colour+size | Quantity text | Verdict |
|---|---|---|---|---|
| Hand-written HSV masks + solidity | production `cube_counter` | 136/136 slots | — | Baseline. 54/54 exact inventories. |
| CNN + BiLSTM + CTC scene-text | EasyOCR (CRNN) | n/a (text only) | 136/136 | Ships in production. 0.045 s/img. |
| Fully convolutional / attention CTC | RapidOCR (PP-OCRv6) | n/a (text only) | 136/136 | Fastest at 0.038 s/img. No recurrence. |
| Generative document VLM | SmolDocling-256M (Idefics3) | n/a (text only) | 136/136 | 268× slower than EasyOCR for zero accuracy gain. |
| Dual-encoder contrastive VLM | CLIP ViT-B/32, zero-shot | 128/136 slots, 39/54 images | n/a | Works, but loses to hand-tuned HSV. |
| Pretrained semantic segmentation | FCN-ResNet50, DeepLabV3-MobileNetV3 | 2/189 and 72/189 masks | n/a | Wrong tool: COCO has no gem class. |

The OCR engines represent three recognizer families, not four: EasyOCR and OnnxTR are recurrent
CRNN-style systems, RapidOCR's PP-OCRv6 is fully convolutional/attention-based CTC, and SmolDocling
is a generative vision-language model. The downloaded-weight evidence and the engine results are
documented in the [OCR experiments report](./ocr_experiments.md).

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

## 3. Pretrained segmentation

The pretrained segmentation comparison and its null-result interpretation have moved to
[`segmentation_experiments.md`](./segmentation_experiments.md). In brief, generic COCO segmenters
did not provide reliable gem masks on the 189 evaluated slots; the HSV baseline remains the better
fit for this color-defined task.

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

## Reproducing the gem-detection experiments

```
# HSV bound provenance
.venv/bin/python -m experiments.experiment_scripts.hsv_sampling

# CLIP zero-shot gem classification (writes clip-none.json)
.venv/bin/python -m experiments.experiment_scripts.run_counter_experiments \
    --detector clip --clip-min-score 0.5 \
    --images experiments/experiment_files/cropped_output \
    --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json \
    --output experiments/experiment_files/experiments/clip-none.json

# Fast test suite (add -m "not slow" to skip the pretrained-model tests)
.venv/bin/python -m pytest tests -q
```

For OCR and segmentation matrix commands, see their respective reports:
[`ocr_experiments.md`](./ocr_experiments.md) and
[`segmentation_experiments.md`](./segmentation_experiments.md). The gem-detection artifact is
`experiments/experiment_files/experiments/clip-none.json`.

OnnxTR is retained in the OCR matrix as historical comparison data. Its result files stay tracked
so the earlier numbers remain checkable.