# Third-party notices

This project uses the following third-party components. They are installed from
PyPI at runtime and are **not** vendored into this repository or into the
release zip. Copyright in each remains with its respective holders.

## RapidOCR — OCR engine

- **Package:** [`rapidocr`](https://pypi.org/project/rapidocr/) (version 3.10.1 at
  the time of the v0.1.0 release)
- **Used for:** reading the quantity printed under each gem. The project calls it
  with the text detector and angle classifier disabled (recognition-only).
- **License:** Apache License 2.0
- **Copyright:** Copyright (c) 2021 RapidOCR Authors / RapidAI
- **Source:** <https://github.com/RapidAI/RapidOCR>
- **License text:** <https://github.com/RapidAI/RapidOCR/blob/main/LICENSE>

### Model weights

RapidOCR downloads its ONNX weights on first use. Per `MODEL_LICENSES.md`, which
ships inside the `rapidocr` wheel:

> All models registered in `rapidocr/default_models.yaml` are licensed under the
> Apache License, Version 2.0 (`Apache-2.0`), without exception.

- **Model copyright:** held by Baidu and/or the applicable PaddleOCR rights
  holders. RapidOCR does not claim ownership of the upstream weights and its
  conversions do not remove upstream copyright.
- **Weights used by this project:** `PP-OCRv6_rec_small.onnx` (recognition).
  With the detector and classifier disabled, the `PP-OCRv6_det_small` and
  `ch_ppocr_mobile_v2.0_cls` weights are not loaded.
- **Upstream:** [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR), also
  Apache-2.0.

Because these weights are downloaded by the RapidOCR package rather than
redistributed here, the Apache-2.0 redistribution obligations attach to RapidOCR
and to anyone who re-packages the weights. The model licence file is installed
alongside the package; see
`rapidocr-*.dist-info/licenses/MODEL_LICENSES.md` in your environment.

## ONNX Runtime — inference engine

- **Package:** [`onnxruntime`](https://pypi.org/project/onnxruntime/)
- **Used for:** running the RapidOCR ONNX models on the CPU.
- **License:** MIT
- **Copyright:** Copyright (c) Microsoft Corporation
- **Source:** <https://github.com/microsoft/onnxruntime>

## Other Python dependencies

Each is installed from PyPI and carries its own licence; the full resolved set is
pinned in `uv.lock`.

| Package | License |
|---|---|
| `opencv-python-headless` | Apache-2.0 (OpenCV); wheel packaging by opencv-python authors, MIT |
| `numpy` | BSD-3-Clause (with bundled 0BSD / MIT / Zlib / CC0-1.0 components) |
| `Pillow` | MIT-CMU |
| `gradio` | Apache-2.0 |
| `py7zr` | LGPL-2.1-or-later |
| `pyclipper` | MIT |
| `Shapely` | BSD-3-Clause |
| `PyYAML` | MIT |
| `omegaconf` | BSD-3-Clause |
| `tqdm` | MPL-2.0 and MIT |
| `colorlog` | MIT |
| `requests` | Apache-2.0 |

`py7zr` is LGPL-2.1: it is used as an unmodified, dynamically imported library,
which the LGPL permits. It is only needed if you feed the counter `.7z` files.

Experiment-only extras (not part of the shipped counter, and not installed by
default) additionally use `easyocr`, `torch`, `torchvision`, `transformers` and
`onnxtr`, each under its own licence, including
[EasyOCR's Apache-2.0](https://github.com/JaidedAI/EasyOCR/blob/master/LICENSE).

## Game imagery

The gem icons in `assets/cube_images/` and the sample screenshots in
`experiments/experiment_files/samples/` and in the release zip depict game
assets from *hololive Dreams*. All rights in that imagery remain with COVER Corp.
and the respective rights holders. They are included here only so the counter's
interface and its regression check work; they are not covered by any licence
grant from this project.

This project is an unofficial fan-made companion. It is not affiliated with,
endorsed by or supported by COVER Corp. or hololive production. RapidOCR,
PaddleOCR, ONNX Runtime and the other components listed above are likewise
unaffiliated with this project, and nothing here implies their endorsement.
