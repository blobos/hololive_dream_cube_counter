# Plan history

## 2026-11-29 — Initial variable-resolution crop plan

- Moved the crop, eye-safe/Flux, and orb-handling notes from `brainstorm.md` into
  the plan as an experiment, implementation tasks, and a deferred experiment.
- Put a diagnostic crop comparison and visual review before production changes:
  the 2048x921 samples use a wider aspect ratio and one wraps items to a second
  row, while the production counter expects six equal-width slots.
- Kept the 1920x1080 crop as the compatibility baseline. No production code was
  changed.

## 2026-11-29 — Preliminary four-image crop probe

- Compared the existing 1080p crop, proportional scaling, and a temporary
  dialog-relative candidate on the supplied screenshots.
- The candidate dialog and grid bounds included all tiles and quantity pills in
  all four samples. Proportional scaling missed the second row in the two-row
  phone image.
- Kept production integration blocked pending review and broader validation:
  the probe depends on a normalized sample point and brightness thresholds.
- The diagnostic overlays are in the session files directory, not the
  repository.

## 2026-11-29 — Moved color-cast work into the crop phase

- Added the two warm-filter screenshots to the early geometry experiment because
  their color cast affects both gem HSV classification and the panel appearance.
- A sample-relative panel-color probe found the panel in both warm screenshots,
  with approximate bounds `(231, 107, 1136, 689)`, but the broad grid crop
  included a `Macro Started` label. The plan now requires isolating tile regions
  rather than treating the entire horizontal band as gem-only.
- Added a neutral-patch experiment. Warm quantity-pill patches are strongly
  red/yellow shifted; a preliminary per-channel adjustment moved one green gem's
  hue closer to an unfiltered sample. These were not matched captures, so no
  correction is approved for production.
- Rejected a single "whitest pixel" as a production reference. The sampled
  bright-pixel percentile was clipped in red; compare robust known UI patches
  against that estimate instead.
- Checked quantity-pill patches in the four filter-off images: their median BGR
  values were within a channel spread of 5-8. The two warm samples had a spread
  of 106, supporting the pill background as a candidate neutral swatch. The
  warm pair is only one similar cast level; added controlled synthetic casts as
  a limited model test, not as proof of real filter behavior.
- The user identified the four prior screenshots as filter-off controls. The
  plan now uses their stable pill colors as the reference and asks whether the
  two warm screenshots represent the same cast intensity.
