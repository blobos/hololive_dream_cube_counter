# To do

Remaining work before the CIS606 submission. Everything in `docs/` is written and every number in
it is reproducible; this list is what is still open.

Status at the time of writing: 209 tests pass, 54/54 exact inventories on the unfiltered set,
and 54/54 on the deduplicated colour-cast set with pill-neutral white balance.

---

## 1. Promote row-aware counting and panel detection into production — flags done

The experiment modules already worked and are tested; this was the promotion.

- [x] `experiments/experiment_scripts/row_counting.py` — count each quantity-pill row separately so
      wrapped dialogs stop inheriting fixed vertical fractions.
- [x] `experiments/experiment_scripts/panel_detection.py` — locate the dialog panel instead of
      assuming `CROP_BOX = (363, 335, 1557, 560)` at 1920x1080.
- [x] `experiments/experiment_scripts/color_normalization.py` — the pill-referenced white balance.

Wired into `cube_counter.py` behind CLI flags, with the default path unchanged:

- [x] `--row-aware` — fixed 1080p geometry provider; combine with `--auto-crop` for panel detection.
- [x] `--auto-crop` — panel detection for single-row counting; the panel provider with `--row-aware`.
- [x] `--color-normalization none|pill-neutral` — pill-referenced white balance.

`count_gems(..., row_aware=, auto_crop=, color_normalization=)` and
`run_pipeline(..., row_aware=, auto_crop=, color_normalization=)` expose the same options to a UI.
The production counter lazy-imports the three validated modules, so a default run gains no import
cost. Moving them out of `experiments/` is the remaining packaging step:

- [ ] Move `row_counting.py`, `panel_detection.py` and `color_normalization.py` into the production
      tree. The flags already work through lazy imports; this changes no behaviour.

Notes:

- Row-aware needs the colour detector and `--color-normalization none`. It is validated on the
  unfiltered set; the deduplicated yellow-filter run without normalization scored 0/54 exact
  (`yellow-rows-fixed-dedup.json`). The earlier 7/55 stray-capsule note refers to the original
  pre-dedup set.
- `--crop-mode panel` and `--crop-mode fixed` are two geometry providers for the same row counter.
  `fixed` keeps the hard-coded left/right/pitch and measures only the rows, so a single-row 1080p
  dialog is unchanged by construction.
- The orb is always the last item in row-major order and moves to row 2 when the grid wraps. It
  drops out on its own as an occupied pill with no dominant gem colour, so nothing may exclude it
  by position — a dialog without an orb would then lose a real gem.

Validated after promotion (202 tests pass):

- 54/54 exact on the unfiltered 1080p archive under `--row-aware`: all eight totals match the
  committed ground truth (`unfiltered-rows-fixed.json` is 54/54, zero absolute error).
- 2/2 on the 2048x921 phone pair: the single-row image under `--auto-crop`, the wrapped image under
  `--row-aware --auto-crop`.
- 3/3 on the dual-row set under both `--row-aware` and `--row-aware --auto-crop`, with the same
  totals as the experiment providers (row 2 holds real gems, not only the orb).

---

## 2. ~~Add the second two-row example~~ — done

Three 1920x1080 captures that wrap onto a second row are hand-labelled in
`experiments/experiment_files/dual_row/`: 391 and 394 hold six gems plus two gems and the orb;
392 holds six gems plus one gem and the orb. The exported ground truth has zero unreviewed and
zero flagged images.

- [x] Capture a second dialog that wraps onto two rows.
- [x] Add it to `experiments/experiment_files/dual_row/`.
- [x] Hand-label it in the slot ground truth.
- [x] Confirm the row counter agrees: 3/3 exact under both `--crop-mode panel` and
      `--crop-mode fixed`, zero absolute error (`dual_row_panel.json`, `dual_row_fixed.json`).
- [x] Confirm the promoted production path agrees: 3/3 exact under `--row-aware` and
      `--row-aware --auto-crop`, with the same totals as the experiment providers.

One wrapped example was thin evidence for a claim about wrapped dialogs. Together with the
2048x921 phone pair, the three new captures turn "works on the case I found" into "works on
wrapped dialogs".

---

## 3. ~~Add a reproducibility fixture~~ — done

The 54-image evaluation set is the author's own captures and is not redistributed, which meant a
fresh clone could run the unit tests but could not reproduce a single experiment result.

- [x] Commit a representative subset: `experiments/experiment_files/samples/` (8 images, 892 KB).
- [x] `manifest.json` describes why each image was chosen.
- [x] `ground_truth.json` gives the expected inventory per image.
- [x] `tests/test_samples_fixture.py` runs the real pipeline over the subset and asserts 8/8 exact,
      and also asserts the subset still covers the hard cases (many-label, single-label, 6+ labels).
- [x] `!experiments/experiment_files/samples/` in `.gitignore` so the subset is not caught by the
      rule that excludes the full evaluation set.
- [x] `tests/test_pipeline_fixture.py` falls back to the sample subset, so the end-to-end regression
      test no longer silently skips on a fresh clone when the full capture set is absent.

Verified: `8/8 exact images (100.0%); 0 mismatched labels; absolute quantity error 0`.

---

## 4. Open items that affect the write-up

These are not code tasks, but they constrain what the paper can claim.

- [x] **Report cross-cohort model coverage accurately.** OCR ablations cover all
      four supported cohorts (113 images total); segmentation comparisons cover
      408 slots. Alternate OCR cohorts have inventory-level scoring only, while
      slot-level OCR text scoring is available for the unfiltered set.
- [ ] **Do not quote per-class accuracies.** `red small` and `red big` have 5 labelled slots each;
      `green small` is 40% of the data. Aggregate figures (54/54, 136/136) are fine. Per-class
      figures should be reported as counts (`5/5`), not rates.
- [ ] **State the CPU-only constraint.** `torch.cuda.is_available()` is `False`: the RTX 4090 is
      unusable because the driver reports 12.4 and torch is a CUDA 13 build. Every timing in `docs/`
      is CPU wall-clock. This is a portability claim, not an apology — the pipeline runs anywhere.
- [ ] **Decide whether to fix the CUDA driver.** Only needed if GPU timings are wanted. The
      conclusions do not depend on them.
- [ ] **Five framework families are available**, comfortably over the brief's minimum of three:
      CNN+BiLSTM+CTC (EasyOCR), fully-convolutional CTC (RapidOCR), generative VLM (SmolDocling),
      dual-encoder contrastive (CLIP), pretrained segmentation (FCN/DeepLabV3). Verified from the
      weights, not the model names — see `docs/framework_families.md`.
- [ ] **OnnxTR is a fourth CRNN implementation, not a fourth family.** Its recorded results remain in
      `ocr_engine_matrix.md`; it is excluded from current runs.

---

## 5. Still missing for submission (not started)

Outside the scope of the code work.

- [ ] Course paper, 18-20 pages, 5,000-6,000 words excluding references and appendices.
      A ready-to-use drafting prompt is in [docs/report_prompt.md](./docs/report_prompt.md) — it
      carries the nine required components, the measured numbers, and the honesty constraints.
- [ ] Reference list — the repository currently has **no citations at all**. At minimum: CRAFT,
      CRNN, PP-OCR, SmolDocling, CLIP, Idefics3, EasyOCR, OpenCV, and dataset provenance.
- [ ] Academic integrity / generative-AI acknowledgement.
- [ ] Slides, 20-25, under 5 MB, images JPG at 1920x1080 or less, 12-15 minutes.
- [ ] `requirements.txt` — install steps currently live only in `README.md` prose.
- [ ] `LICENSE`.