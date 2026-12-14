<!-- Section 3: the problem statement, the formal task definition and the baseline algorithm.
     The OCR-task framing and the reader-family comparison live in 2-Background.md. -->

# 3 Problem formulation and baseline pipeline

## 3.1 The problem

On its surface this is a small optical character recognition (OCR) problem: find a short number on a
screenshot, read it, add it up. It is hard because the number sits in an interface built to be looked
at, not measured, and five properties put a pipeline at risk.

**Small, low-contrast digits.** Ink and surface are close in luminance, so a threshold separates them
only when two groups exist, and a stroke in a `1` or `7` may be barely a pixel wide. The decimal point
in `4.1K` is a blob a coarse threshold drops or fuses, and losing it changes the quantity by an order
of magnitude. Designs that cut before they classify, Tesseract being the standard example (Smith,
2007), commit this error first.

**Tight crop margins.** A loose crop pulls in the capsule's rounded ends, which read as a zero or a
six; a tight one clips a glyph, and a truncated five can read as a three. No recognizer repairs this,
because the information was discarded first.

**Color cast.** A display filter shifts every pixel's hue, and a cube is called yellow by testing its
hue against a range, so a shifted frame moves it out of that range or into a neighboring one. Reading
and classification share that dependence, so one cast breaks both: a reader can be right on the
characters yet wrong on the inventory because the label is wrong.

**Layout variation.** The dialog can shift, a row of six slots can wrap, and phone captures differ in
size and aspect ratio, so no coordinate measured on one capture transfers to another.

**Compounding and silent failure.** The output is a total, not per-slot answers a human would check,
so a misread quantity announces nothing: no flag, only a slightly different number in a sum. The
exact inventory score is therefore the right measure, and a reader can be right on the characters
yet wrong on the answer by filing `4.1K` under the wrong cube.

## 3.2 Input and output

An instance is a 1920×1080 screenshot of the in-game resource dialog, or a folder of them. A dialog
shows at most six slots in one row; a slot holds a cube, identified by color and size, or the orb, a
non-cube item. Each occupied slot prints its quantity in a *quantity pill*, the light capsule whose
visible surface is the *pill band*.

![A resource dialog with six cube slots, cube icons and quantity pills](figures/fig04-input-dialog.png)

*Figure 4. One input as the counter receives it: the in-game resource dialog with cube icons in
rounded tiles and, beneath each, the pill band on which the quantity is printed. The orb, a
non-cube item, occupies one slot here, and the dialog wraps onto a second row.*

The output is an *inventory*, a mapping from label to quantity, where a label pairs a cube color with a
size; absent labels are omitted and a folder total sums by label.

## 3.3 Assumptions

The baseline holds only under these assumptions: a fixed crop; one row of six equal-width slots; pill
occupancy, where a slot is occupied exactly when its pill band is present; HSV separability of cube
color; and shape sizing, where small and big cubes differ enough for one cutoff to separate them.

## 3.4 Steps

1. **Crop and split.** The crop box isolates the dialog and divides into six equal-width slots.
2. **Occupancy.** A slot is occupied when most of its pill band is light and low-saturation, which
   admits the orb without presuming which slots are empty.
3. **Color and size.** Each occupied slot is compared with one HSV mask per cube color; the dominant
   color wins, and a slot with none is dropped. Size comes from *solidity*, a blob's area over its
   convex hull's.
4. **OCR.** The pill band is cropped, trimmed, upscaled, normalized to grayscale and passed to
   EasyOCR, with detection first and a recognition-only fallback.
5. **Parse and sum.** A trailing K, M or B expands to thousands, millions or billions, and quantities
   accumulate per label.

```mermaid
flowchart LR
    A[screenshot] --> B[crop dialog]
    B --> C[six slots]
    C --> D[pill occupancy]
    D --> E[color + size]
    E --> F[OCR]
    F --> G[parse K/M/B]
    G --> H[inventory]
```

*Figure 5. The baseline pipeline: one screenshot becomes one per-image inventory.*

![Stages of the baseline pipeline on a single dialog](figures/fig06-baseline-stages.png)

*Figure 6. The baseline pipeline on one dialog, panel by panel: the crop and slot grid, the HSV
masks for each cube color, the per-slot threshold signals that decide occupancy and color, the tiles
whose outlines feed the solidity test, and the pill-band crops and raw readings at the OCR stage.*

## 3.5 Optional extensions

Three modes exist, off by default and outside the baseline path: panel-relative auto-crop, row-aware
counting, and pill-referenced white balance.

## 3.6 Limits

Each assumption of Section 3.3 is an axis of failure argued in Section 3.1: the fixed crop fails if
the dialog moves or the resolution changes, the single row fails if a dialog wraps, a cast degrades
color calls unless recalibrated, small or clipped digits can be misread, and a missed slot removes a
label even when its quantity read correctly.

Sources: `docs/usage.md`, `docs/framework_families.md`, `docs/ocr_experiments.md`,
`docs/cube_counter_experiments.md`.
