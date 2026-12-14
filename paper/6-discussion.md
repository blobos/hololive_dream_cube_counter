# 6 Discussion

## 6.1 What the evidence supports

The white-balance result is the headline, and its insight matters more than its number: the quantity pill appears in every dialog, so the scene carries its own calibration target where a hard-coded constant stood in. Layout results are weaker: pill-row-derived geometry, panel-relative cropping, wrapped dialogs, and 2048×921 phone captures all work, yet two phone and three dual-row images indicate direction, not strength. No family wins on accuracy: EasyOCR and RapidOCR both read every labeled slot and SmolDocling matches them far slower, so a small specialized reader suffices.

## 6.2 Limitations

The HSV bounds are hand-tuned, and measurement exposes the cost: a saturation floor of 120 keeps only 51–88% of each class's cube pixels, and MIN_SLOT_PCT and MIN_COLOR_DOMINANCE are co-tuned to that signal, so changing the bounds without re-checking both breaks detection. Red spans 173–179 and 0–31, so one band cannot represent it. Pill-referenced white balance was tested on two 1080p sets only, and the phone and dual-row cohorts are small. Slot labels exist only for the unfiltered cohort, so alternate-cohort figures cannot separate OCR error from missed or misclassified cubes. Class imbalance blocks per-class claims: green small is 54 of 136 slots and each red class has five, so 5/5 stays a count, never 100%. Timings are CPU-only.

## 6.3 Null results, reported honestly

Segmentation is a null result with a structural cause, not a tuning failure: COCO has no cube class, so FCN returned empty masks on 187 of 189 slots, and fine-tuning would need labeled cube masks the project does not have. CLIP is the more instructive loss: it cannot say that no cube is present, and a softmax over eight labels must name something, so it invented 41 cubes out of orbs. Negative prompts stopped that invention without yielding a usable threshold, making this a textbook open-set failure that the hand-written pipeline already handles through its color-dominance test.

## 6.4 Risks and responsible use

The optional capture macro automates client interaction, placing it inside terms-of-service and fair-play debate; it is a convenience with those implications, not a neutral utility. The pipeline only reads screenshots the player already holds and never injects into the game, and the tool is a consumer quality-of-life aid, not an official integration. The generative-AI use disclosure belongs outside the word count.

## 6.5 Future work

The central direction is moving from counting cubes to recovering the full board state: capture the whole Holomem Board, as in Figure 1, and determine which nodes already hold a cube and where, not just per-label totals, which turns a counter into a board-state reader. Beyond it: task-specific segmentation with labeled cube masks, calibration across more color casts, larger phone and dual-row cohorts, a per-tile ground-truth set, and HSV bounds re-derived from measurement with the coupled thresholds re-checked.