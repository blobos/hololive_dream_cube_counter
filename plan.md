# Plan: Variable-layout and color-robust gem counting

## Tasks for human

### Capture a wrapped 1920x1080 dialog

Wrapping at 1080p is confirmed by one image (`Screenshot (243).png`: six gems,
then the orb alone on a second row), so this is now a nice-to-have: a 1080p
dialog whose *second row holds real gems* (or an eighth tile) would test the
wrapped branch with more than just the orb. One screenshot is enough; add the
yellow-filtered twin if it is cheap, since the filtered path is where the pill
selection picks up a stray capsule. Put the image in an ignored folder such as
`experiments/experiment_files/different_resolution/pc_wrapped/`, then:

```bash
.venv/bin/python -m experiments.experiment_scripts.panel_detection \
  --images experiments/experiment_files/different_resolution/pc_wrapped --save-crops
.venv/bin/python label_gems.py --no-crop \
  experiments/experiment_files/experiments/panel_overlays/crops \
  --state experiments/experiment_files/pc_wrapped.state.json \
  --export experiments/experiment_files/pc_wrapped_ground_truth.json
.venv/bin/python -m experiments.experiment_scripts.run_counter_experiments \
  --images experiments/experiment_files/different_resolution/pc_wrapped \
  --ground-truth experiments/experiment_files/pc_wrapped_ground_truth.json \
  --crop-mode fixed --row-aware
```

The result decides whether the fixed provider keeps `pitch = (right - left) / 6`
or has to measure the pitch too, if the dialog shrinks its tiles instead of
growing.

### Create hand-verified color-experiment labels

The current inputs are under `experiments/experiment_files/color_experiment_inputs/`
(not `temp/test_images/`). Label each set separately. Leave the labeler blank
and enter the quantities visible in each screenshot; keep the two state files
separate so they do not overwrite existing labels.

```bash
.venv/bin/python label_gems.py \
  experiments/experiment_files/color_experiment_inputs/unfiltered \
  --state experiments/experiment_files/color_experiment_labels/unfiltered.json \
  --prefill blank
.venv/bin/python label_gems.py \
  experiments/experiment_files/color_experiment_inputs/yellow_filter \
  --state experiments/experiment_files/color_experiment_labels/yellow_filter.json \
  --prefill blank
```

After reviewing both sets, export their ground-truth files:

```bash
.venv/bin/python label_gems.py \
  --state experiments/experiment_files/color_experiment_labels/unfiltered.json \
  --export experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json
.venv/bin/python label_gems.py \
  --state experiments/experiment_files/color_experiment_labels/yellow_filter.json \
  --export experiments/experiment_files/color_experiment_labels/yellow_filter_ground_truth.json
```

These ground-truth files are inputs to the paired `none` versus `pill-neutral`
experiments documented in
[`docs/color_normalization_experiments.md`](docs/color_normalization_experiments.md).
Keep the label states until the ground-truth files have been exported and checked.

## Goal

Keep the current 1920x1080 crop behavior as the geometry baseline while making
the counter work across responsive layouts and varying yellow color casts. The
eventual processing must locate every item tile and quantity pill, classify gem
colors reliably, and exclude the Holomem/orb tile.

## Decisions and current evidence

- The production crop is `(363, 335, 1557, 560)` for 1920x1080 images.
- The supplied phone images are 2048x921 and have a wider aspect ratio.
- The phone examples have responsive layouts: one has items on two rows, while
  the other has a single row. Scaling the existing rectangle by image dimensions
  cannot reliably find every row.
- The local `Screenshots.7z` and `Screenshot_yellow_filter.7z` archives contain
  54 and 55 images respectively, all at 1920x1080. Screenshots 177 and 178 in
  the yellow-filter archive share the same inventory label; 178 is excluded
  from the 54-image working set and ground truth. The filter-off set is the
  control; the filtered set supplies one dominant cast level, not a range of
  strengths.
- The new warm-filter examples show that a fixed HSV range for the purple dialog
  and the gem colors may change under a yellow cast. The cast can affect both
  panel localization and gem classification.
- `cube_counter.py` currently divides the crop into six equal-width slots and
  assumes the last occupied slot is the orb. A correct larger crop alone will
  not make a wrapped, variable-length grid count correctly.
- The orb is always the **last item in row-major order**, so in a wrapped dialog
  it is the final tile of the second row (confirmed by the maintainer, visible
  in `phone_holodori_237.jpeg`). `experiment_scripts/row_counting.py` therefore
  still rejects it by colour dominance rather than by position: a dialog
  without an orb would otherwise lose a real gem, and `ORB_IS_LAST_TILE` only
  decides whether an unclassified tile is reported as the expected orb or as a
  likely lost gem.
- Row-aware counting now has two geometry providers behind one counter:
  `panel_detection.locate_items` (dialog overlay) and
  `row_counting.geometry_from_crop` (hard-coded `CROP_BOX` horizontal grid,
  rows measured from pills). The fixed provider scores 54/54 exact on the
  hand-labelled 1080p set, identical to the shipped counter, and the phone pair
  stays 2/2, so the hard-coded path no longer needs a crop tall enough to hold
  a wrapped row.
- No single-row 1080p capture wraps beyond seven tiles, and only
  `Screenshot (243).png` wraps at all (six gems, then the orb on a second row
  232 px lower), so PC wrapping is confirmed but represented by one image. The
  fixed provider's wrapped branch counts that image exactly; a capture with a
  wrapped row holding more than just the orb would still be worth having.
- Do not change production cropping or HSV classification until diagnostic
  experiments produce reviewable results. Keep 1080p geometry and unfiltered
  labeled-image counts as regression baselines; do not assume 1080p means
  unfiltered.

## Preliminary experiment

A temporary OpenCV probe was run on the four supplied images; it did not change
production code. Sampling the dialog's muted purple fill near the center found a
large connected panel region in all four. A bright-pixel row profile inside that
panel then produced candidate grid bounds:

| Image | Dimensions | Candidate grid crop `(left, top, right, bottom)` |
|---|---:|---:|
| `Screenshot (257).png` | 1920x1080 | `(353, 319, 1567, 539)` |
| `Screenshot (237).png` | 1920x1080 | `(353, 318, 1567, 539)` |
| `phone_holodori_237.jpeg` | 2048x921 | `(556, 270, 1589, 653)` |
| `phone_holodori_257.jpeg` | 2048x921 | `(556, 273, 1589, 460)` |

Manual inspection of the overlays showed all item tiles and quantity pills
inside the candidate bounds, including both rows in `phone_holodori_237.jpeg`.
The proportional crop for the phone images was too wide and ended at y=478,
cutting off that second row. The broad candidate crop also captured a small
`Macro Started` overlay in one sample, so the final solution should identify
individual item tiles or row extents rather than include the entire panel band.

On the two new warm-filter screenshots, sampling the panel's own brown fill and
matching nearby pixels found a dialog-sized component in both. This suggests
sample-relative color or edge geometry can avoid a hard-coded purple hue. The
attachments are 1365x768; the detected panel bounds were approximately
`(231, 107, 1136, 689)`. A broad panel-relative crop found the item rows in both,
but also included the `Macro Started` label in `Screenshot (160).png`, so this
is not yet a production-ready item crop.

The quantity-pill patches are consistent across the four filter-off screenshots:

| Filter-off image | Median pill BGR | Channel spread |
|---|---:|---:|
| `Screenshot (257).png` | `[239, 233, 233]` | 6 |
| `Screenshot (237).png` | `[238, 233, 233]` | 5 |
| `phone_holodori_237.jpeg` | `[240, 232, 232]` | 8 |
| `phone_holodori_257.jpeg` | `[238, 232, 233]` | 6 |

The warm-filter examples measured `[127, 178, 233]` for `Screenshot (160).png`
and `[127, 179, 233]` for `Screenshot (124).png` (channel spread 106 in both).
This supports using the quantity-pill background as a candidate neutral
reference after locating it. The two warm samples appear to represent a similar
cast level, so they do not establish robustness across yellowing intensities.

The archive-backed experiment prototype found a pill reference in all 54
filter-off screenshots and all 55 files in the original yellow-filter archive
(now 54 in the deduplicated working set) by taking the median of bright pixels
in the existing quantity-pill band. The median references were
`[239, 233, 233]` and `[127, 179, 233]` respectively. This is a fixed-crop
experiment, not a general dialog or pill detector.

A per-channel adjustment based on the warm pill shifted a sampled green gem hue
from 65 to 77, closer to the unfiltered sample's hue of 80, but the screenshots
are not matched captures and the test patch was selected manually. The median
BGR of the brightest 1% of pixels was `[135, 196, 255]`, with the red channel
clipped. These results make neutral-patch normalization worth testing, not
proven.

## Task list

### Phase 1: Validate geometry and color hypotheses

#### Task 1: Locate the dialog and item tiles across layouts

**Status:** In progress

**Description:** Compare the current fixed crop, proportional scaling, and
dialog-relative or edge-based approaches across the 1920x1080, 2048x921, and
warm-filter examples. Generate overlays for panel bounds and individual tile
plus quantity regions. Keep dialog localization, grid/row localization, and
tile localization as separately inspectable stages.

**Acceptance criteria:**
- [ ] Each image's actual dimensions and color cast are handled correctly.
- [ ] Every item tile and quantity pill is captured, including wrapped rows;
      headings, footer controls, and `Macro Started`/`Recording` labels are
      excluded from item regions.
- [ ] Dialog detection does not depend on a fixed purple hue.
- [ ] Overlays make panel, row, and tile detection failures easy to review.
- [ ] The 1920x1080 fixed crop is retained as a comparison baseline.

**Verification:** Inspect overlays for all six supplied screenshots, including
the two warm-filter images. Compare the candidate detections with hand-marked
tile bounds. Add more aspect ratios or casts if the anchor or threshold appears
sample-specific.

**Dependencies:** None.

**Files likely touched:** `experiments/`, and possibly `tests/` for focused
checks.

**Estimated scope:** Small.

#### Task 2: Evaluate color-cast normalization

**Status:** In progress; inventory-accuracy validation pending

**Description:** In development-only experiments, compare color classification
with no correction, a robust white/neutral reference patch from known UI
elements (such as quantity pills or dialog border), and a whole-image
bright-pixel estimate. Prefer a known UI patch over the single whitest pixel;
do not assume any brightest pixel is neutral. Apply candidate per-channel
normalization before the existing HSV masks and inspect how it changes both gem
colors and the dialog candidate.

**Acceptance criteria:**
- [ ] Use a robust statistic over a located neutral UI region, not one pixel.
- [ ] Compare at least one-color and mixed-color inventories at multiple
      yellowing intensities, including unfiltered controls.
- [ ] Use controlled synthetic casts only to test the assumed channel-gain
      model; do not treat synthetic results as proof of real filter behavior.
- [ ] Verify that correction improves color labels without merging distinct gem
      colors or introducing false positives from the UI.
- [ ] Establish whether channel gains are adequate; if not, keep the experiment
      exploratory rather than adding a more complex transform speculatively.
- [ ] If no reliable neutral patch can be found, report that limitation rather
      than applying an ungrounded correction.

**Verification:** Use matched or manually labeled screenshots, compare per-gem
color results before and after each correction, and save diagnostic overlays
and masks. The two warm screenshots alone are not a matched accuracy set.

**Dependencies:** Task 1 must locate the dialog/UI regions used to sample a
neutral patch.

**Files likely touched:** `experiments/`, and possibly `tests/` for focused
checks.

**Estimated scope:** Small to medium.

### Checkpoint: Geometry and color review

- [ ] Agree that item regions are isolated across the supplied layouts and
      exclude overlay labels.
- [ ] Review color-normalization results and decide whether more matched
      filtered/unfiltered examples are needed.
- [ ] Decide whether the target is crop-only support or complete mobile
      counting, including wrapped rows and orb exclusion.

### Phase 2: Integrate validated crop and color strategies

#### Task 3: Supporting non-1080p and warm-filter screenshots

**Status:** Blocked on Phase 1 checkpoint

**Description:** Integrate only the dialog/grid localization and color
normalization supported by Phase 1. Preserve existing 1920x1080 geometry and
already-cropped-strip behavior. Report an explicit failure when localization
or neutral-patch confidence is insufficient instead of guessing.

**Acceptance criteria:**
- [ ] Existing 1920x1080 crop behavior and unfiltered labeled-image results
      remain unchanged.
- [ ] Non-1080p crops include validated tile regions and exclude unrelated UI.
- [ ] Color compensation is applied only when its reference is reliable and
      keeps gem color classification correct on labeled filtered examples.
- [ ] Unrecognized or low-confidence layouts fail visibly with useful
      diagnostics.

**Verification:** Focused crop and color-normalization tests; run the existing
labeled-image regression and new filtered-image comparisons.

**Dependencies:** Tasks 1 and 2, plus the Phase 1 checkpoint.

**Files likely touched:** `cube_counter.py`, `tests/`, and directly related
documentation.

**Estimated scope:** Medium.

### Phase 3: Count responsive, multi-row grids

#### Task 4: Supporting variable item counts and wrapped rows

**Status:** Deferred until Task 3

**Description:** Replace the assumption that a crop is exactly six equal-width
columns with item detection that can enumerate tiles across one or more rows and
associate each tile with its quantity. Define and test how the Holomem/orb tile
is excluded; do not rely on a crop boundary to solve that rule.

**Acceptance criteria:**
- [ ] Tiles and quantity labels are associated correctly in row-major order
      across the supplied one-row and two-row layouts.
- [ ] The orb is excluded without dropping a real gem tile.
- [ ] Hand-checked per-image inventories match for the new mobile examples.
- [ ] Existing 1080p inventory results remain unchanged.

**Verification:** Focused layout tests and end-to-end comparisons against
hand-checked ground-truth inventories, followed by the existing regression suite.

**Dependencies:** Task 3.

**Files likely touched:** `cube_counter.py`, `tests/`, and possibly
`experiments/`.

**Estimated scope:** Medium; split further if tile detection and OCR association
cannot be verified as one focused change.

## Open questions

- Are the supplied phone screenshots representative of the layouts to support,
  or should we collect more resolutions and item counts before implementation?
- The two supplied warm screenshots and the 54 unique yellow-filter working
  images have nearly identical pill samples. Collect real screenshots at
  additional cast strengths; synthetic casts can probe the channel-gain model
  but are not evidence of real-filter accuracy.
- Should Task 1 stop at producing a crop of the full grid, or is mobile counting
  (including multi-row tile detection and orb exclusion) the required outcome?
- ~~Is the orb always the final tile in visual row-major order, including
  wrapped layouts?~~ Answered: yes. The orb is the last item in row-major order
  and can be the final tile of a wrapped row, as seen in
  `phone_holodori_237.jpeg`. Row-aware counting still rejects it by colour
  dominance so a dialog without an orb cannot lose a real gem.

## Risks

| Risk | Impact | Mitigation |
|---|---|---|
| Yellowing changes panel and gem hues | Fixed HSV bounds may misclassify gems or miss the panel | Compare sample-relative/edge geometry and neutral-patch normalization on filtered and unfiltered examples |
| Responsive wrapping changes the grid shape | A single rectangle may crop the grid but still fail the six-slot counter | Treat grid cropping and row-aware tile counting as separate tasks |
| Brightest pixels are colored or clipped | White-point estimate can produce a wrong correction | Prefer a robust, known UI-neutral patch; use whole-image bright pixels only as a comparison |
| The available samples are not representative or matched | A detector or color transform may overfit them | Review whether more layouts and matched filtered/unfiltered captures are needed at the Phase 1 checkpoint |
| Sample images are ignored under `experiments/experiment_files/` | Image-based tests may become unreproducible | Keep tracked ground-truth labels and reports separate from the ignored image and archive directories |

## Change process

Update this plan as tasks are completed or their scope changes. Record meaningful
plan changes, their reason, and the affected tasks in `plan-history.md` instead
of preserving obsolete task text here.
