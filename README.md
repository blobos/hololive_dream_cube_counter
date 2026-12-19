# Hololive Dreams Cube Counter

Counts the gems on a Hololive Dreams member board from screenshots, then adds the quantities you type in from your inventory.

<img width="512" height="619" alt="the counter output" src="./assets/gradio-ui.png" />

<img width="1280" height="720" alt="a member board" src="https://github.com/user-attachments/assets/18568926-1fdd-484f-ad27-e5cd59e0aa3e" />

For each 1920x1080 screenshot it finds which of the six slots hold a gem, works out the colour and the size (small or big), reads the quantity printed under it with OCR, and sums everything across all your screenshots.

## What the production version uses

The shipped counter is `cube_counter.py`. `cube_counter.ipynb` is a standalone Colab copy of the same pipeline, not an import of it, so the two are updated separately.

| Concern | Production default |
|---|---|
| Entry point | `python cube_counter.py` on the command line, or `run_pipeline()` from Python |
| Gem detection | HSV colour masks (`DETECTOR = "color"`), with `MIN_SLOT_PCT = 5.0` and `MIN_COLOR_DOMINANCE = 2.1` |
| Small or big | The gem's shape solidity, split at `SIZE_SOLIDITY_THRESHOLD = 0.92` |
| Slot occupancy | The light quantity-pill band under each gem (`PILL_ZONE_FRAC = (0.73, 0.89)`) |
| OCR | RapidOCR (PP-OCRv6, ONNX), recognition-only (detector and angle classifier off), CPU-only; no PyTorch |
| Geometry | Fixed 1080p crop `CROP_BOX = (363, 335, 1557, 560)`, split into 6 equal-width slots; single-row dialogs |
| Archives | `.zip` through the standard library, `.7z` through `py7zr` (falling back to `pyunpack`/`patool`) |
| Optional modes | `--row-aware`, `--auto-crop` and `--color-normalization pill-neutral` are off by default and lazily imported when used |
| Not the default | Template matching, CLIP, and the alternative OCR engines (OnnxTR, SmolDocling) |

It scores 54/54 exact inventories on the unfiltered 1920x1080 evaluation set, and 113/113 across the four supported cohorts when the matching optional mode is enabled. The evidence is in the [experiment reports](./docs/cube_counter_experiments.md).

## TL;DR

1. Play at 1920x1080 and capture the board. `1080_macro_scrnsht.ahk` clicks through the game for you, or take the screenshots by hand.
2. Point the counter at the screenshots themselves (one or many), or put them in a zip, a 7z, or a folder.
3. Run `python cube_counter.py screenshot.png` (or `python cube_counter.py Screenshots.zip`), or open [`cube_counter.ipynb`](cube_counter.ipynb) in [Google Colab](https://colab.research.google.com/) and press Count gems.
4. Type in the quantities from your inventory when it asks.

## Colab, without installing anything

Open [`cube_counter.ipynb`](cube_counter.ipynb) in [Google Colab](https://colab.research.google.com/), run the cells from the top, and use the interface in the last cell. The first cell installs the dependencies. You only need your screenshots, dragged in as image files or as a zip / 7z of them. A plain CPU runtime is all it needs.

## Install

```bash
pip install rapidocr onnxruntime opencv-python numpy Pillow
pip install py7zr              # only if you have .7z files (zip needs nothing extra)
```

`.7z` files are read with [py7zr](https://pypi.org/project/py7zr/), which is pure Python, so no 7-Zip program has to be installed. If py7zr is missing the script falls back to `pyunpack` / `patool`, and those do need an external unpacker (`7z`, `7zz` or `unar`) on your `PATH`.

There is **no PyTorch and no GPU requirement**. OCR is RapidOCR running on ONNX Runtime in recognition-only mode, so the install is small and CPU-only. The small ONNX weights download on first use, so the first run needs internet.

## Usage

Pass screenshots directly (`.png`, `.jpg`, `.jpeg`, `.bmp`, one or many), or any mix of `.zip` and `.7z` files and folders. Nesting is handled: zips inside zips and archives inside folders get opened as well.

```bash
python cube_counter.py screenshot.png
python cube_counter.py *.png                           # several screenshots at once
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

## Web interface

`app.py` runs the same pipeline behind the Gradio UI from the last notebook cell, without Jupyter. Upload screenshots (`.png`, `.jpg`, `.jpeg`, `.bmp`) or zips / 7z files of 1920x1080 screenshots or already-cropped 1194x225 strips, choose optional row-aware counting, auto-panel crop, or pill-neutral color normalization, then press **Count gems**. These options default to off / `none`; pill-neutral is for yellow-filtered captures, requires the color detector, and cannot be combined with row-aware counting. The Colab notebook exposes the same options.

```bash
python app.py                  # local UI plus a public *.gradio.live share link
GRADIO_SHARE=0 python app.py   # local only, http://127.0.0.1:7860
PORT=7861 python app.py        # pick a different port
```

With [uv](https://docs.astral.sh/uv/): `uv run python app.py`. The share link is public to anyone who has it and lasts for up to a week while the process keeps running, so stop the process when you are done. Press Ctrl-C to shut the UI and its tunnel down.

## Auto capturing screenshots (Windows only, optional)

`1080_macro_scrnsht.ahk` is an [AutoHotkey v2](https://www.autohotkey.com/) script that clicks through the game's pages and takes the screenshots for you. It needs Windows' built-in Win + PrtScn shortcut and a 1920x1080 game window titled `hololive-Dreams`. I have run it a few times; I am not responsible if clicking like this ever gets your account banned. The controls, the per-cycle steps, the settings and the registry loop counter are in [the macro notes](./docs/macro.md).

## Documentation

| Document | Contents |
|---|---|
| [Usage and configuration](./docs/usage.md) | The pipeline, detection assumptions, every `CONFIG` setting, template setup, colour tuning, debugging, folders, speed and limitations |
| [Macro notes](./docs/macro.md) | The AutoHotkey screenshot capture script in full |
| [Development notes](./docs/development.md) | Tests, experiments, the Python API, and open work |
| [Experiment log](./docs/cube_counter_experiments.md) | The chronological record behind the shipped settings |
| [Framework overview](./docs/framework_families.md) | The five framework families and the gem-detection comparisons |
| [OCR experiments](./docs/ocr_experiments.md) | Every OCR engine against every preprocessing mode |
| [Segmentation experiments](./docs/segmentation_experiments.md) | Pretrained segmentation masks against the HSV masks |
| [Colour normalization](./docs/color_normalization_experiments.md) | The pill-neutral white balance and its results |
| [Report prompt](./docs/report_prompt.md) | The drafting brief for the course paper |

## Credits and licence

OCR is [RapidOCR](https://github.com/RapidAI/RapidOCR) (Apache-2.0), running on
[ONNX Runtime](https://github.com/microsoft/onnxruntime) (MIT) with the PP-OCRv6
weights from [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) (Apache-2.0).
Third-party component licences, model terms and the game-imagery notice are in
[THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md).

The project itself is released under the [MIT licence](./LICENSE).

This is an unofficial fan-made companion; it is not affiliated with, endorsed by
or supported by COVER Corp. or hololive production.
