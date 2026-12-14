<!-- Section 4. Owns the proposed innovation only: the principle, its three
     instantiations, and the justification. The formal task definition and the
     baseline live in paper/3-problem-formulation.md; all numbers and cohorts
     live in the experiments chapter (paper/5-experiments.md,
     renumbered to Section 5 by the parallel renumbering). -->

# 4 Innovation: measuring what the baseline assumed

## 4.1 The organizing principle

The baseline in Section 3 rests on three facts about each capture that it never checks: where the
dialog sits, how its items are arranged, and what white looks like under the display settings in
force. Each entered the code as a *constant*, fixed once and applied unchanged to every later image. A
*measurement* is the opposite: computed from the image being processed, at *inference time*, and valid
only for that image.

The chapter makes one claim, applied three times:

> All three components replace a hard-coded constant with a quantity measured
> from the input at inference time.

Sections 4.2 to 4.4 instantiate it, and Figure 7 shows how the three measured quantities enter the
pipeline. The baseline's failures cluster on the axes of Section 3.1 where a constant did the work of
a measurement, so the repair is to make the assumption observable; recognition was not the failing
stage.

```mermaid
flowchart TB
    IMG["screenshot of one dialog"]
    IMG --> S1["stage 1 · crop<br/>was: one fixed 1920×1080 rectangle<br/>now: crop bounded by the measured panel"]
    S1 --> S2["stage 2 · slot grid<br/>was: six slots at fixed height fractions<br/>now: row count, baselines and pitch measured from pills"]
    S2 --> S3["stage 3 · occupancy and color<br/>was: HSV masks tuned on one capture<br/>now: masks applied after gains measured from the pill band"]
    S3 --> S4["stage 4 · OCR, parse, sum"]
    S4 --> OUT["inventory"]

    M3["M3 · panel extent<br/>sample panel fill, grow the largest matching region"]
    M2["M2 · quantity pills<br/>bright, low-saturation, uniform size, grouped into rows"]
    M1["M1 · pill white point<br/>median bright pill color, one gain per channel"]

    M3 ==>|supplies the panel| S1
    M2 ==>|supplies rows and pitch| S2
    M1 ==>|supplies the gains| S3
    M1 -.->|too few samples| FAIL["explicit failure for this image,<br/>no color call made"]
```

*Figure 7. Where measurement replaces assumption. Each solid arrow carries a
measured quantity into a stage that previously held it as a constant; the dotted
arrow is a measurement whose failure is a declared outcome, not a silent
fallback.*

## 4.2 Pill-referenced white balance (color cast)

**The assumed constant.** One hue, saturation and value (HSV) interval per cube color, each stating by
hand where a cube's color lands under one illumination.

**What is measured instead.** A per-channel gain derived from the *pill band*, the light strip on
which the game prints each quantity, since every image contains that near-neutral surface by
construction.

**How it is obtained.** Figure 9 states the procedure. The one design point it does not make explicit is
that the gains are applied before any HSV comparison, so occupancy and color detection both act on
corrected values; Figure 8 shows the cubes separating once they are.

![A yellow-filtered dialog crop before and after pill-referenced white balance](figures/fig08-color-cast-before-after.png)

*Figure 8. Pill-referenced white balance applied to one yellow-filtered dialog. Left: the
unmodified crop, where the cast shifts the panel fill and every cube hue. Right: the same crop
after per-channel gains measured from the pill band are applied, with pixels that clipped
during correction marked in red.*

**Why the replacement is principled.** A white balance estimates the illumination: an observed pixel
value is a surface's reflectance times the light falling on it, so an unknown illuminant becomes
solvable once a surface of known reflectance is visible. Photography calls that surface a gray card,
and this scene ships its own. The constant removed is not a tunable parameter but an unstated claim
that the illuminant never changes.

Two details matter. The guard exists because a wrong white point produces confident misclassification
that no later stage can detect, so refusing the image keeps the failure attributable. The neutral
target stays fixed, so only the observation is measured.

```text
PROCEDURE calibrate_dialog(crop)

  1. Find the pill band.
     Take the horizontal strip at the height where the game
     prints quantities, as a fraction of the crop's height.

  2. Sample the bright, low-saturation pixels in that band.
     Keep pixels brighter than a brightness floor and less
     saturated than a saturation ceiling. Discard the rest.

  3. Guard against an unreliable sample.
     If fewer than a minimum number of pixels survived, or if
     any channel's median is zero:
         STOP for this image and report "no reliable pill
         reference". Do not fall back to the uncorrected crop.

  4. Compute one gain per color channel.
     For each channel, divide the neutral target value by that
     channel's median over the surviving samples.

  5. Apply the gains.
     Multiply every pixel of the whole crop by its channel's
     gain, clipping each result to the valid pixel range.
     Record what percentage of pixels clipped.

  6. Continue.
     Return the corrected crop and the recorded gains. Every
     later color comparison reads the corrected crop only.
```

*Figure 9. Calibration from the pill band: steps 1 to 3 measure and guard,
steps 4 to 5 apply the gains, and step 6 returns a measured crop.*

## 4.3 Pill-row-derived geometry (layout)

**The assumed constant.** One row of six equal-width slots at fixed fractions of the crop height,
defining the bands searched for pills and for cube tiles.

**What is measured instead.** The row count, each row's baseline, and the slot pitch between
adjacent slot centers.

**How it is obtained.** Pills are found as bright, low-saturation capsules of near-uniform width and
height, separating them from text fragments and the larger currency pills, and grouped into rows by
their top edge. Each row's pills give its baseline and occupied columns, and the fullest row gives the
pitch; tile height is a fraction of that pitch, so each row's cube window sits above its own pills. Six
columns are kept as a property of the dialog, so what is measured is where each sits and how many rows
the dialog uses.

**Why the replacement is principled.** The feature supplying the layout is the one the baseline
already relied on to signal occupancy: occupancy is layout evidence read at one slot, row structure is
the same evidence read across the dialog, so no second detector or layout model is needed. The row
count becomes measured rather than declared, which is what makes a wrapped dialog countable, and a
pill outside the column count is reported rather than dropped, so a geometry error stays visible.

![A wrapped dual-row resource dialog](figures/fig10-dual-row-dialog.png)

*Figure 10. A dialog that wraps onto a second row. The baseline's fixed single-row grid can only
cover the first row; pill-row-derived geometry measures both baselines separately, so the cubes on
the second row are counted too.*

## 4.4 Panel-relative auto-crop (resolution and placement)

**The assumed constant.** A fixed pixel rectangle in a 1920×1080 frame.

**What is measured instead.** The dialog panel's extent, with the slot crop
derived inside it.

**How it is obtained.** The panel fill is sampled at the image center, and the largest connected
region within a color tolerance of that sample is grown and closed into a panel mask. Pill detection
then runs inside the panel, the slot grid is measured from those pills, and the crop is clamped to the
panel bounds, so a crop relative to the panel survives a shifted or resized one. Figures 11 and 12 show
the measurement and its product on one phone capture, held at a resolution and aspect ratio the 1080p
constants were never set for.

![A phone screenshot with the detected dialog panel outlined](figures/fig11-panel-overlay.png)

*Figure 11. A 2048×921 phone capture with the detected dialog panel outlined and the measured pill
boxes marked inside it. The panel and the slot grid are measured from this image, not taken from the
1080p constants.*

![The slot crop derived from the measured panel](figures/fig12-panel-crop.jpeg)

*Figure 12. The slot crop derived from the panel measured in Figure 11. Both rows of the dialog are
retained, and the crop is bounded by the panel rather than by a fixed rectangle in the original
frame.*

**Why the replacement is principled.** The frame coordinates were always a proxy for the panel the
game draws, so measuring it removes the indirection. The panel test compares against the image's own
sampled fill rather than a fixed color value, so it survives the same cast that broke the HSV masks,
and the panel bounds bound the crop, so a pill measured outside them signals a detection error rather
than a layout variant.

## 4.5 Why this is a framework change, and why these three

A preprocessing step has parameters fixed when the program is written, and it changes pixel values
while leaving intact what the program assumes about its input. Here each transformation's parameter is
estimated per image instead, so the stages acquire a precondition and a failure mode and pass on
measured values: a crop, a row list and a white point. A retuned constant is fitted to the condition
that broke it and keeps the same exposure to the next, since a second filter would need a second
retune, indefinitely; a measured quantity is re-estimated for every image, so one implementation
covers a family of conditions provided the reference object is present, which is why the guards exist
and why the evidence stays with the recorded cohorts.

The three map one to one onto the difficulty axes, and they are exactly the baseline constants that
encode something about the capture rather than about the objects counted. The thresholds that remain,
the per-color intervals, the minimum slot-percentage, dominance over the runner-up and the size cutoff,
describe cubes, not captures: an interval chosen once from evidence is still a constant, whereas these
three are re-derived every run, and that exhausts the constants of this kind.

## 4.6 What the design produced

The effect appears where the argument predicts; Section 5 reports the figures, their controls and
their failures, and this chapter claims only the mechanism.