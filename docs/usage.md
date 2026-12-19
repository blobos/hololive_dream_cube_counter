# Usage and configuration

Everything about running `cube_counter.py`, tuning it, and what it creates. For the short version see the [README](../README.md); for the experiment evidence behind the defaults see [the experiment log](./cube_counter_experiments.md).

## How it works

```
images / zips / folders
   │  expand_archives()          stage loose images, extract archives (incl. nested)
   ▼
screenshots
   │  crop_images()              crop to the gem strip using CROP_BOX
   ▼
cropped strips
   │  count_gems()               one image at a time:
   │     find_occupied_slots()       which slots hold an item (the orb is included)
   │     apply_color_thresholds()    HSV colour masks (default)
   │     detect_gems_by_grid()       colour per slot + small/big from the gem's shape
   │       or detect_gems_by_template()   match slots to saved gem icons (alternative)
   │     ocr_all_slots()             read the number under each gem
   │     build_inventory()           {"red small": 4100, ...}
   ▼
cumulative_gem_count()           sum all images → totals
   ▼
add_extra_gems()                 optional manual additions
```

Each stage is its own function, so you can edit or replace one without touching the others.

`expand_archives()` takes any mix of screenshots (`.png`, `.jpg`, `.jpeg`, `.bmp`, one or many), `.zip` / `.7z` archives, and folders. Loose image files are staged into `temp/extracted_images/_loose_images/` with collision-safe names, so every later stage still works on folders. The same path given twice is counted once, and a file that is neither an image nor an archive is reported and skipped.

### Assumptions the detection makes

- The cropped strip is split into 6 equal-width slots.
- The quantity pill sits under each gem, at roughly 72% to 90% of the strip height.
- Gems fill slots from the left with no gaps. Every occupied slot is checked against the gem colour masks, so an orb is omitted without assuming it is the last occupied slot. A tile must have one clearly dominant gem colour, and an orb with a strong match to a single gem colour can still be misclassified.
- A slot counts as occupied when its light quantity pill is present.
- Small and big come from the gem's shape. Small gems are diamonds (solidity around 0.98) and big gems are four-point stars (around 0.7 to 0.85). Raw pixel counts overlap too much between the two sizes to be reliable, so they are not used.

If your screenshots are laid out differently, change the config values below.

## Configuration

Everything you are likely to tweak is in the `CONFIG` block at the top of `cube_counter.py`.

| Setting | Meaning |
|---|---|
| `CROP_BOX` | `(left, top, right, bottom)` crop applied to full screenshots, set for 1920x1080 |
| `NUM_SLOTS` | Number of slot columns (6) |
| `DETECTOR` | `"color"` (default) or `"template"` |
| `GEM_ZONE_BOTTOM_FRAC` | Colour masks only look at the top part of the strip (the gem tile), so the blue digits cannot read as a blue gem |
| `PILL_ZONE_FRAC`, `PILL_MIN_FRAC` | Where to look for the quantity pill, and how much of it must be present, to call a slot occupied |
| `SIZE_SOLIDITY_THRESHOLD` | Shape cutoff. At or above is a small diamond, below is a big star. |
| `TEMPLATE_DIR` | Folder of saved gem icons |
| `TEMPLATE_MIN_SCORE` | Match score (0 to 1) a slot needs to count as a gem |
| `SLOT_TEMPLATE_BOX` | Which patch of the gem tile is saved as a template |
| `MIN_SLOT_PCT` | `"color"` mode: percentage of a slot's pixels that must match a colour |
| `MIN_COLOR_DOMINANCE` | `"color"` mode: how many times stronger the top colour mask must be than the runner-up |
| `TEXT_ROI_TOP_FRAC` | Where the quantity text starts vertically (0.72 means 72% down the strip) |
| `TEXT_ROI_TRIM_X_FRAC` | Side margin trimmed off each slot before OCR, which drops the capsule border |
| `OCR_UPSCALE` | How much the text crop is enlarged before OCR |
| `OCR_ALLOWLIST` | Characters OCR (RapidOCR) is allowed to return |
| `LABEL_ORDER`, `EMOJI` | Output order and emoji |

## Template setup (optional alternative)

This is only needed if you set `DETECTOR = "template"`. That detector compares each slot with saved icons of the eight gems (four colours, small and big). Anything that does not match, such as an empty slot or the orb tile, is ignored. Create the templates once from screenshots that between them show every gem:

```python
make_templates("Screenshot (180).png", ["red small", "red big", "green small", "green big"])
make_templates("Screenshot (182).png", ["blue small", "blue big", None, "yellow small", "yellow big"])
```

Give the labels left to right, one per slot, and use `None` for slots to skip (empty slots, the orb, a gem you already saved). The templates go to `gem_templates/`. In Colab that folder disappears when the runtime resets, so re-run this each session or copy the folder to Google Drive.

Templates assume the same resolution and `CROP_BOX` as the screenshots you made them from. If you change resolution, make new templates.

## Tuning colours (`DETECTOR = "color"`)

When an occupied slot matches no colour, the script prints `WARNING: slot N has an item but no colour matched` instead of silently dropping it. That warning is your cue to adjust the bounds.

Colour detection lives in `get_tuned_gem_bounds()`. Values are OpenCV HSV, with H from 0 to 179 and S and V from 0 to 255.

Each colour is a list of ranges, so a colour can have more than one band. Red ships with one band, and the second is there as a comment:

```python
"red": [([160, 60, 80], [179, 255, 255])],
# If red is being missed, it probably also needs the low-hue side of
# the wrap. Uncomment this second band (and tune it):
#   ([0, 60, 80], [10, 255, 255]),
```

The other three colours ship with a single band each, and use a saturation floor of 120 rather than red's 60.

Red is the awkward one. Its hue sits at both ends of the scale, roughly 0 to 10 and 160 to 179, so a single range only catches one side. If red gems are being missed, add the second band. A commented-out example is in the script.

A workflow for tuning:

1. Run on a problem screenshot with `--debug`.
2. Open `debug_output/<name>_mask_<color>.png`. White means the pixel matched. If a gem is not white, the bounds are too tight. If the background is white, they are too loose.
3. Check the printed `Slot %` lines. A slot needs at least `MIN_SLOT_PCT` to count as a gem.
4. Adjust the bounds and repeat.

### Measuring the bounds instead of guessing

The shipped bounds are hand-tuned, and the saturation floor of `120` is higher than the gems need. It keeps only 51.4% to 88.4% of each class's own pixels. The counter still works because `MIN_SLOT_PCT` and `MIN_COLOR_DOMINANCE` are tuned to that reduced signal, so the three constants are coupled: changing the colour bounds without re-checking the two thresholds will break detection. [The framework notes](./framework_families.md#does-the-shipped-bound-contain-its-class) have the per-class table.

To see the measured distribution per colour, and the bounds the labels actually support:

```bash
python -m experiments.experiment_scripts.hsv_sampling
```

It reads `experiments/experiment_files/cropped_output` by default and reports each class's hue centre, its 0.5th and 99.5th percentile hue span, and what fraction of that class's gem pixels the current bound captures. Run it before editing bounds rather than eyeballing mask PNGs.

## Debugging detection

With `--debug` in colour mode, each detected slot prints its colour match and shape solidity, for example `slot 1: red big (colour 15.8%, solidity 0.81)`. If a size is wrong, compare its solidity with `SIZE_SOLIDITY_THRESHOLD`.

In template mode each slot prints its best match and score, for example `slot 4: best 'blue small' score 0.23 (below threshold, ignored)`. Real gems should score close to 1.00 and non-gems well under `TEMPLATE_MIN_SCORE`. If a real gem scores low, make a new template from it.

`python debug_one.py <screenshot>` puts every stage of one image side by side as separate PNGs and as one contact sheet: crop, colour masks, per-slot percentages, size contours, the selected OCR engine's crop, and its raw text. Select an engine and preprocessing mode with `--engine easyocr|rapidocr|onnxtr|smoldocling` and `--preprocess current|tight`. It writes `debug_one/<name>/01_strip.png` through `07_contact_sheet.png`, plus `00_normalization.png` when you pass `--color-normalization pill-neutral`.

| `debug_one.py` flag | What it does |
|---|---|
| `--row-aware` | Locate the dialog panel and debug each quantity row separately, one folder per row (`row0/`, `row1/`) |
| `--color-normalization none\|pill-neutral` | Visualise the experimental white balance from the pill band |
| `--engine`, `--preprocess` | Select the OCR engine and crop preprocessing shown in the OCR stages |
| `--crop-mode none\|fixed\|panel` | Select input geometry; defaults to panel for row-aware, otherwise fixed |
| `--no-ocr` | Skip OCR and dump detection stages only |
| `--no-crop` | Treat the input as already cropped. Ignored with `--row-aware`. |
| `--out`, `--zoom` | Output folder, and the scale of `01_strip.png` |

For example, `--out experiments/experiment_files/debug/rapidocr/tight/yellow-filter` keeps that engine/preprocess/cohort under its own folder, with each image's stages nested below it.

## Debugging OCR

With `--debug`, each OCR read prints like `slot 2: OCR '1K' -> 1000`, and the exact image the OCR saw is saved as `debug_output/<name>_slot<N>_ocr.png`. If numbers are misread, look at that image first, then adjust `TEXT_ROI_TOP_FRAC`, `TEXT_ROI_TRIM_X_FRAC` or `OCR_UPSCALE`.

OCR runs without a text detector. That works because `preprocess_slot_text` already trims the capsule border off the slot crop, so the recogniser only ever sees the digits. This is engine-specific: EasyOCR's recogniser read the rounded pill ends as digits (`325` came back as `43250`, `820` as `08200`, `50` as `6500`) and needed its detector to fix them. RapidOCR's does not, so it ships recognition-only.

## Checking the numbers by hand

`label_gems.py` is a small tkinter window for typing in what the slots actually say, so the pipeline can be checked against something known.

```bash
python label_gems.py                                        # opens on the first unlabelled screenshot
python label_gems.py --build-prefill ~/Downloads/holocube    # cache what the pipeline reads, then exit
python label_gems.py --prefill ocr                          # start with the pipeline's values filled in
python label_gems.py --export tests/fixtures/holocube_ground_truth.json
```

The image sits at the top with the six slots numbered underneath. Below it are the eight gem fields (red, blue, yellow, green, each small and big), each with a thumbnail of the tile the pipeline assigned to that label. Type the number you see, so `4100`, `4.1K` and `1,800` all work, and leave a field blank when that gem is not there.

| Key | Action |
|---|---|
| `Tab` / `Shift+Tab` | next / previous field |
| `Enter` | save and go to the next image |
| `Shift+Enter` | save and go to the previous image |
| `Ctrl+E` | this screenshot has no gems: save and move on |
| `Ctrl+K` | skip this screenshot, counted neither way |
| `F2` | flag it: the detection looks wrong |
| `F3` | show or hide what the pipeline read, next to each field |
| `Ctrl+S` | save now |
| `Ctrl+G` | jump to an image number |
| `Ctrl+=` / `Ctrl+-` | zoom the image |
| `Esc` | save and quit |

Other flags: `--state PATH` picks the progress file (default `labels.json`), `--no-crop` skips the crop, `--zoom` sets the starting scale, and `--start N` opens at image N.

Progress goes to `labels.json` on every keystroke, so quitting loses nothing. `Enter` refuses to advance while a field is unreadable or the image is empty, which is what `Ctrl+E` is for. `--export` writes the ground truth and prints where the pipeline prediction and your labels disagree, value by value.

## Folders it creates

| Folder | Contents |
|---|---|
| `temp/extracted_images/` | Unpacked archives, one subfolder per archive, plus `_loose_images/` for screenshots passed as plain files |
| `temp/cropped_output/` | Cropped strips. Duplicate filenames get `_2`, `_3`, and so on. |
| `gem_templates/` | Gem icons for template detection, created by `make_templates` and never deleted automatically |
| `debug_output/` | Only with `--debug`: OCR crops, plus colour masks in colour mode |

`temp/extracted_images/` and `temp/cropped_output/` are working folders. A normal run deletes and recreates both at startup. `--no-crop`, `--row-aware` and `--auto-crop` skip the pre-crop, so they clear only `temp/extracted_images/` and leave `temp/cropped_output/` alone. The last run's outputs stay available for inspection until the next run, so remove `temp/` by hand when you no longer need them.

## Speed

OCR is the slow part. Because RapidOCR runs recognition-only, each slot costs one small recogniser pass rather than a detector pass plus a recogniser pass. Everything runs on CPU. The first run of a session is slower because the ONNX weights download and load once.

There is no GPU path and nothing to configure: the shipped OCR is CPU-only by construction.

## Limitations

- The OCR allowlist is digits, `.` and `k`/`K`, so quantities with an `M` or `B` suffix are not read from images. `parse_quantity` does understand `K`, `M` and `B` for manually typed extras.
- If OCR cannot read a number, that slot counts as 0. Use `--debug` to catch these.
- When two colours both match one slot, the stronger match wins.
- Duplicate screenshots are counted twice, so make sure your zips do not overlap.
- A single-row 1920x1080 dialog is the default supported case. Wrapped two-row dialogs are supported with `--row-aware` (fixed 1080p geometry) or `--row-aware --auto-crop` (panel detection); single-row panel crops use `--auto-crop`. Row-aware has been validated on the unfiltered set (54/54 exact). A deduplicated yellow-filter run with no color normalization scored 0/54 exact; see the [per-image failure record](../experiments/experiment_files/experiments/yellow-rows-fixed-dedup.json). The separate pill-neutral path scores 54/54 on the yellow-filter set.