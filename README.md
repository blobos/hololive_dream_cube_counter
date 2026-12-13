# Hololive Dreams Cube Counter

Counts the gems on a Hololive Dreams member board from screenshots, then adds the quantities you type in from your inventory.

<img width="649" height="1242" alt="the counter output" src="https://github.com/user-attachments/assets/e5b1783f-d83c-4db9-9020-6e1aaf9ac7fd" />

<img width="1280" height="720" alt="a member board" src="https://github.com/user-attachments/assets/18568926-1fdd-484f-ad27-e5cd59e0aa3e" />

For each 1920x1080 screenshot it finds which of the six slots hold a gem, works out the colour and the size (small or big), reads the quantity printed under it with OCR, and sums everything across all your screenshots.

## TL;DR

1. Play at 1920x1080 and capture the board. `1080_macro_scrnsht.ahk` clicks through the game for you, or take the screenshots by hand.
2. Put the screenshots in a zip, a 7z, or a folder.
3. Run `python cube_counter.py Screenshots.zip`, or open [`cube_counter.ipynb`](cube_counter.ipynb) in [Google Colab](https://colab.research.google.com/) and press Count gems.
4. Type in the quantities from your inventory when it asks.

## Colab, without installing anything

Open [`cube_counter.ipynb`](cube_counter.ipynb) in [Google Colab](https://colab.research.google.com/), run the cells from the top, and use the interface in the last cell. The first cell installs the dependencies. You only need your screenshots, as files or as a zip / 7z of them. A CPU runtime works; pick a GPU runtime if you have one, and the CPU-or-GPU cell shows you which device you got.

## Install

```bash
pip install easyocr opencv-python numpy Pillow
pip install py7zr              # only if you have .7z files (zip needs nothing extra)
```

`.7z` files are read with [py7zr](https://pypi.org/project/py7zr/), which is pure Python, so no 7-Zip program has to be installed. If py7zr is missing the script falls back to `pyunpack` / `patool`, and those do need an external unpacker (`7z`, `7zz` or `unar`) on your `PATH`. Without one they fail with `patool can not unpack`.

EasyOCR downloads its models on first use, so the first run needs internet. It uses the GPU when one is available and falls back to CPU otherwise. Set `USE_GPU = False` to force CPU.

## Auto capturing screenshots (Windows only, optional)

`1080_macro_scrnsht.ahk` is an [AutoHotkey v2](https://www.autohotkey.com/) script that clicks through the game's pages and takes the screenshots for you. It needs Windows' built-in Win + PrtScn shortcut, which saves each screenshot as a PNG in `C:\Users\<you>\Pictures\Screenshots` (named `Screenshot (180).png`, `Screenshot (181).png`, ...). I have run it a few times. I am not responsible if clicking like this ever gets your account banned.

### Before you run it

- Install AutoHotkey v2. The script starts with `#Requires AutoHotkey v2.0`.
- Run the game in 1080p (1920x1080) and fill the screen. Every click position is an absolute screen coordinate recorded at that size, and `CROP_BOX` and the template icons assume 1080p screenshots too.
- The game window must be titled `hololive-Dreams` (a Unity window). If the script cannot find it, it does nothing.
- Start from the screen the first click expects. Take one screenshot on the first holomem in the main menu first, then watch a full cycle to confirm every click lands where it should.

### Controls

| Key | Action |
|---|---|
| `F1` | Start or stop the macro. Stopping takes effect within about 50 ms, between steps. |
| `F6` | Quit the script completely. |

A "Macro Started" tooltip stays on screen while the macro runs. It appears in the screenshots, but in the top-left of the dialog, above the area that `CROP_BOX` keeps.

### What one cycle does

1. Clicks `#next` at (1858, 554).
2. Double-clicks `#holomemboard` at (414, 564).
3. Clicks `#reset` at (534, 988) as a burst of 10 to 21 quick clicks, randomised, mostly 10 to 17.
4. Presses Win + PrtScn to save a screenshot of the "Reset the Holomem Board?" dialog.
5. Clicks `#exit reset` at (1555, 161) to close the dialog, then presses `Esc`.

It never clicks the dialog's own Reset button. It opens the dialog to capture the materials list, then closes it. Delays between steps are randomised at about 0.8 to 2 seconds each and add up to 5 to 10 seconds of waiting per cycle, on top of the click and glide time.

### Settings at the top of the script

| Setting | Meaning |
|---|---|
| `MouseSpeedMultiplier` | How fast the cursor glides. Higher is faster. Default `8`. |
| Click coordinates | The `SmoothClick(x, y)` lines in `PerformMacroTasks()`. Change them if your layout differs. |
| Burst sizes | The `Random(10, 13)`, `Random(14, 17)` and `Random(18, 21)` lines for the `#reset` click. |

### Loop counter

Every cycle adds 1 to a number in the Windows registry at `HKEY_CURRENT_USER\SOFTWARE\1080_macro_scrnsht.ahk`, value `i`. It is never reset automatically, so it counts cycles across all runs. Delete that registry value to start from 0.

### Then count the gems

```bash
python cube_counter.py Screenshots.zip
```

Point it at a zip of `Pictures\Screenshots`, at the folder itself, or at a 7z. Remove unrelated screenshots from that folder first, since every image in it is counted.

## Usage

Pass any mix of `.zip` and `.7z` files and folders. Nesting is handled: zips inside zips and archives inside folders get opened as well.

```bash
python cube_counter.py Screenshots.zip
python cube_counter.py a.zip b.zip some_folder/
python cube_counter.py temp/cropped_output/ --no-crop   # images are already cropped
python cube_counter.py Screenshots.zip --row-aware      # dialogs that wrap onto two rows
python cube_counter.py Screenshots.zip --auto-crop      # locate the dialog panel
python cube_counter.py Screenshots.zip --color-normalization pill-neutral
python cube_counter.py Screenshots.zip --debug     # save masks + OCR crops
python cube_counter.py Screenshots.zip --no-extras # skip the manual-extras prompt
```

| Flag | What it does |
|---|---|
| `--no-crop` | Skip the crop step. Use when your images are already just the gem strip. |
| `--row-aware` | Count each quantity-pill row separately, so a dialog that wraps onto a second row is not read as one strip. Needs the colour detector and `--color-normalization none`. |
| `--auto-crop` | Locate the dialog panel instead of using the hard-coded 1080p crop box. With `--row-aware` it selects the panel geometry provider. Cannot be combined with `--no-crop`. |
| `--color-normalization none\|pill-neutral` | White-balance each strip from its quantity-pill band before colour detection. `pill-neutral` needs the colour detector and is not available with `--row-aware`. |
| `--debug` | Print the per-slot colour match and the OCR reads, and save masks and OCR crops to `debug_output/`. |
| `--no-extras` | Do not ask for extra gems at the end. |

At the end it asks for extra gems to add by hand, one prompt per gem type, and Enter skips a prompt. Quantities like `40`, `1K` and `4.1K` all work.

## How it works

```
zips / folders
   │  expand_archives()          extract archives (including nested ones)
   ▼
screenshots
   │  crop_images()              crop to the gem strip using CROP_BOX
   ▼
cropped strips
   │  count_gems()               one image at a time:
   │     find_occupied_slots()       which slots hold an item (last one = orb, skipped)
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
| `OCR_ALLOWLIST` | Characters OCR is allowed to return |
| `USE_GPU` | Use the GPU for OCR if one is available |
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

The shipped bounds are hand-tuned, and the saturation floor of `120` is higher than the gems need. It keeps only 51.4% to 88.4% of each class's own pixels. The counter still works because `MIN_SLOT_PCT` and `MIN_COLOR_DOMINANCE` are tuned to that reduced signal, so the three constants are coupled: changing the colour bounds without re-checking the two thresholds will break detection. [The framework notes](./docs/framework_families.md#does-the-shipped-bound-contain-its-class) have the per-class table.

To see the measured distribution per colour, and the bounds the labels actually support:

```bash
python -m experiments.experiment_scripts.hsv_sampling
```

It reads `experiments/experiment_files/cropped_output` by default and reports each class's hue centre, its 0.5th and 99.5th percentile hue span, and what fraction of that class's gem pixels the current bound captures. Run it before editing bounds rather than eyeballing mask PNGs.

## Debugging detection

With `--debug` in colour mode, each detected slot prints its colour match and shape solidity, for example `slot 1: red big (colour 15.8%, solidity 0.81)`. If a size is wrong, compare its solidity with `SIZE_SOLIDITY_THRESHOLD`.

In template mode each slot prints its best match and score, for example `slot 4: best 'blue small' score 0.23 (below threshold, ignored)`. Real gems should score close to 1.00 and non-gems well under `TEMPLATE_MIN_SCORE`. If a real gem scores low, make a new template from it.

`python debug_one.py <screenshot>` puts every stage of one image side by side as separate PNGs and as one contact sheet: crop, colour masks, per-slot percentages, size contours, the OCR crop, and the raw text. It writes `debug_one/<name>/01_strip.png` through `07_contact_sheet.png`, plus `00_normalization.png` when you pass `--color-normalization pill-neutral`.

| `debug_one.py` flag | What it does |
|---|---|
| `--row-aware` | Locate the dialog panel and debug each quantity row separately, one folder per row (`row0/`, `row1/`) |
| `--color-normalization none\|pill-neutral` | Visualise the experimental white balance from the pill band |
| `--no-ocr` | Skip EasyOCR and dump detection stages only |
| `--no-crop` | Treat the input as already cropped. Ignored with `--row-aware`. |
| `--out`, `--zoom` | Output folder, and the scale of `01_strip.png` |

## Debugging OCR

With `--debug`, each OCR read prints like `slot 2: OCR '1K' -> 1000`, and the exact image the OCR saw is saved as `debug_output/<name>_slot<N>_ocr.png`. If numbers are misread, look at that image first, then adjust `TEXT_ROI_TOP_FRAC`, `TEXT_ROI_TRIM_X_FRAC` or `OCR_UPSCALE`.

Keep text detection on. EasyOCR's `recognize()` treats the whole crop as a single line, and the rounded ends of the quantity pill get read as digits: `325` comes back as `43250`, `820` as `08200`, `50` as `6500`. `readtext()` finds the text line first and reads all of them correctly.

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

## Tests

```bash
pip install pytest
python -m pytest tests -q
```

The full suite is 184 tests and runs in about 12 seconds on CPU. Two of them load pretrained weights and are marked `slow` in `pytest.ini`; they skip themselves when the weights are unavailable. To leave them out:

```bash
python -m pytest tests -q -m "not slow"     # 182 tests
```

What they cover: quantity parsing, the colour and size decision on strips drawn in code, archive extraction (`tests/test_archive.py` builds its own tiny `.zip` and `.7z`, so no 7-Zip program is needed), the ground-truth export, and every experiment script.

Two end-to-end tests run the real detector and OCR:

- `tests/test_samples_fixture.py` runs the pipeline over the committed 8-image subset in `experiments/experiment_files/samples/` and asserts 8/8 exact inventories plus the hard cases (many labels, a single label, six or more labels). This needs no download and no external screenshots.
- `tests/test_pipeline_fixture.py` runs the full hand-labelled 54-image set from `tests/fixtures/holocube_ground_truth.json` when it is on disk, and falls back to the 8-image subset otherwise. Set `HOLOCUBE_DIR` if the screenshots are not in `~/Downloads/holocube`.

## Experiments

`experiments/` holds the comparisons behind the [framework overview](./docs/framework_families.md), the [OCR report](./docs/ocr_experiments.md), and the [segmentation report](./docs/segmentation_experiments.md). Each script imports the production pipeline rather than copying it, so a variant cannot drift from what ships. The production counter also reaches the validated row-aware, panel-detection and pill-neutral helpers through lazy imports; moving those three modules out of `experiments/` is the remaining packaging step.

| Script | What it measures |
|---|---|
| `run_counter_experiments` | The main comparison. One flag changes one variable: OCR engine, preprocessing, crop mode, detector, occupancy, size heuristic, colour bounds, row awareness, colour normalization |
| `ocr_engine_matrix` | Every OCR engine crossed with every preprocessing mode, in one resumable run |
| `ocr_scoring` | Per-slot OCR accuracy, so a misread cannot hide behind correct detection |
| `hsv_sampling` | Per-class HSV bound provenance |
| `panel_detection` | Locate the dialog panel and its rows instead of assuming `CROP_BOX` |
| `run_segmentation_matrix` | Pretrained segmentation masks against the HSV masks, with the same downstream sizing |

`clip_gems`, `row_counting` and `color_normalization` are libraries. `clip_gems` is reached through the experiment runner's `--detector clip`; `row_counting` and `color_normalization` are also reachable from the production CLI through `--row-aware` and `--color-normalization`.

```bash
# CLIP as the gem detector instead of HSV colour masks
python -m experiments.experiment_scripts.run_counter_experiments \
    --detector clip --clip-min-score 0.5 \
    --images experiments/experiment_files/cropped_output \
    --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json

# Every OCR engine against two preprocessing modes, five images per cell
python -m experiments.experiment_scripts.ocr_engine_matrix --limit 5

# Pretrained segmentation masks vs the HSV masks
python -m experiments.experiment_scripts.run_segmentation_matrix

# Count each quantity row separately, on the hard-coded 1080p crop box
python -m experiments.experiment_scripts.run_counter_experiments \
    --images experiments/experiment_files/color_experiment_inputs/unfiltered \
    --ground-truth experiments/experiment_files/color_experiment_labels/unfiltered_ground_truth.json \
    --crop-mode fixed --row-aware \
    --output experiments/experiment_files/experiments/unfiltered-rows-fixed.json
```

CLIP needs `torch` and `transformers`. The segmentation runner needs `torchvision`. Every optional engine is imported lazily, so the counter keeps working without them:

```bash
pip install rapidocr                      # RapidOCR, PP-OCRv6 ONNX models, bundled
pip install onnxtr                        # OnnxTR, ONNX text recognition
pip install transformers torch            # SmolDocling-256M-preview
```

All of them download their weights on first use. The recorded numbers are CPU wall-clock on a machine whose NVIDIA driver is older than its CUDA build, so `torch.cuda.is_available()` is `False` and ONNX Runtime falls back to CPU.

The 54-image evaluation set is the author's own captures and is not redistributed, so most of these commands need your own screenshots. The 8-image subset in `samples/` runs from a fresh clone and is what `tests/test_samples_fixture.py` uses.

Results live in `experiments/experiment_files/experiments/`. The reference documents are [the experiment log](./docs/cube_counter_experiments.md), [the framework overview](./docs/framework_families.md), [the OCR experiments](./docs/ocr_experiments.md), [the segmentation experiments](./docs/segmentation_experiments.md), and [the colour normalization results](./docs/color_normalization_experiments.md). The detailed [OCR engine matrix](./experiments/experiment_files/experiments/ocr_engine_matrix.md) records per-engine failures. [The report prompt](./docs/report_prompt.md) turns that record into a drafting brief for the course paper.

## Use from Python

The pipeline functions import without running the CLI:

```python
import cube_counter as cc

totals, per_image = cc.run_pipeline(["a.zip", "b.zip"])
totals = cc.apply_extra_gems(totals, {"red small": "2.2k", "blue big": 238})
cc.print_totals(totals)
```

`run_pipeline` never calls `input()`, so it is safe to call from a UI or another script. It only prints progress messages.

## Folders it creates

| Folder | Contents |
|---|---|
| `temp/extracted_images/` | Unpacked archives, one subfolder per archive |
| `temp/cropped_output/` | Cropped strips. Duplicate filenames get `_2`, `_3`, and so on. |
| `gem_templates/` | Gem icons for template detection, created by `make_templates` and never deleted automatically |
| `debug_output/` | Only with `--debug`: OCR crops, plus colour masks in colour mode |

`temp/extracted_images/` and `temp/cropped_output/` are working folders. A normal run deletes and recreates both at startup. `--no-crop`, `--row-aware` and `--auto-crop` skip the pre-crop, so they clear only `temp/extracted_images/` and leave `temp/cropped_output/` alone. The last run's outputs stay available for inspection until the next run, so remove `temp/` by hand when you no longer need them.

## Speed

OCR is the slow part. Measured on CPU here, EasyOCR takes about 70 ms per number with text detection on, which is the correct setting, against about 10 ms with it off, which misreads the pill edges. Low RAM use is normal because the work is compute-bound. The first run of a session is slower because the models download and load once. A GPU runtime is faster if you have one.

If OCR speed matters more than the shipped default, the experiment runner gets 54/54 with `--engine rapidocr --preprocess tight` at 0.0379 s per image, against 0.217 s for EasyOCR's current preprocessing. See the [engine matrix](./experiments/experiment_files/experiments/ocr_engine_matrix.md).

## Limitations

- The OCR allowlist is digits, `.` and `k`/`K`, so quantities with an `M` or `B` suffix are not read from images. `parse_quantity` does understand `K`, `M` and `B` for manually typed extras.
- If OCR cannot read a number, that slot counts as 0. Use `--debug` to catch these.
- When two colours both match one slot, the stronger match wins.
- Duplicate screenshots are counted twice, so make sure your zips do not overlap.
- A single-row 1920x1080 dialog is the default supported case. Wrapped two-row dialogs are supported with `--row-aware` (fixed 1080p geometry) or `--row-aware --auto-crop` (panel detection); single-row panel crops use `--auto-crop`. Row-aware is validated on the unfiltered capture set only, because the yellow cast adds a stray capsule to the pill cluster in 7 of 55 filtered images.

## Open work

[todo.md](./todo.md) holds the current list. The main open items are moving the row-aware/panel helpers out of `experiments/`, the filtered-set row-aware limitation, and the files still missing before submission (`requirements.txt`, `LICENSE`, references).
