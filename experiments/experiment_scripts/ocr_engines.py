"""Alternative OCR engines for the counter experiments.

Every factory here returns a ``recognize(image) -> str`` callable that plugs
into the ``ocr_recognizer`` hook of :func:`cube_counter.ocr_slot_quantity`.
The engines are imported lazily so the rest of the project keeps working
without the optional OCR dependencies installed.

The images handed to a recognizer are always grayscale-equivalent: the shipped
preprocessor returns a gray image replicated across three channels, and the
experiment preprocessors return either that or a plain 2D gray array.

Each engine is used the way it reads these crops best. RapidOCR tries its
full detect-then-recognize pipeline first and falls back to recognition only,
mirroring the ``recognize()`` fallback the shipped EasyOCR path already has.
OnnxTR is used recognition-only because its DB detectors need surrounding
context and return junk boxes on quantity crops.
"""

import re

import cv2
import numpy as np


SMOLDOCLING_MODEL_ID = "docling-project/SmolDocling-256M-preview"
SMOLDOCLING_PROMPT = "What number is written here?"
SMOLDOCLING_MAX_NEW_TOKENS = 24

ONNXTR_REC_ARCH = "crnn_mobilenet_v3_small"

TIGHT_CROP_HEIGHT = 40
TIGHT_CROP_MIN_PILL_AREA = 400
PILL_MIN_VALUE = 200
PILL_MAX_SATURATION = 70

# Chat-template and document markup ("<end_of_utterance>", "<ocr>", ...).
_MARKUP_PATTERN = re.compile(r"<[^<>]{1,40}>")

_engines = {}


def clean_engine_text(text):
    """Drops chat/document markup tokens and collapses the whitespace."""
    if not text:
        return ""
    return " ".join(_MARKUP_PATTERN.sub(" ", text).split())


def ensure_rgb(image):
    """Returns a 3-channel RGB view of an engine input image."""
    if image.ndim == 2:
        return cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
    if image.shape[2] == 4:
        return cv2.cvtColor(image, cv2.COLOR_BGRA2RGB)
    return image


def reset_engine_cache():
    """Forces the next recognizer to reload its models."""
    _engines.clear()


def slot_text_roi(img_bgr, slot_index, num_slots, top_frac, trim_x_frac):
    """Cuts the quantity band of one slot out of a strip."""
    if num_slots < 1:
        raise ValueError("Number of slots must be positive")
    if not 0 <= top_frac < 1:
        raise ValueError("OCR ROI top fraction must be in [0, 1)")
    if not 0 <= trim_x_frac < 0.5:
        raise ValueError("OCR ROI trim fraction must be in [0, 0.5)")

    height, width = img_bgr.shape[:2]
    slot_width = width // num_slots
    if slot_width < 1:
        raise ValueError("Image is too narrow for the requested number of slots")
    if not 0 <= slot_index < num_slots:
        raise ValueError(f"Slot index {slot_index} is outside 0..{num_slots - 1}")

    roi = img_bgr[
        int(height * top_frac):,
        slot_index * slot_width:(slot_index + 1) * slot_width,
    ]
    pad_x = int(roi.shape[1] * trim_x_frac)
    if pad_x:
        roi = roi[:, pad_x:roi.shape[1] - pad_x]
    if roi.size == 0:
        raise ValueError("OCR ROI is empty")
    return roi


def _resize_to_height(gray, out_height):
    scale = out_height / gray.shape[0]
    if scale == 1:
        return gray
    return cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)


def tight_text_crop(img_bgr, slot_index, num_slots=6,
                    top_frac=0.72, trim_x_frac=0.15,
                    out_height=TIGHT_CROP_HEIGHT):
    """Isolates the digits on the quantity pill and crops away its background.

    Detector-based engines only read the tight digit strip well, so this finds
    the bright low-saturation pill inside the slot band, thresholds the ink
    inside it and crops to that ink. When no pill is found the trimmed slot
    band is returned instead, so an unexpected slot still produces an image.
    """
    roi = slot_text_roi(img_bgr, slot_index, num_slots, top_frac, trim_x_frac)

    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    pill = (
        (hsv[:, :, 2] >= PILL_MIN_VALUE)
        & (hsv[:, :, 1] <= PILL_MAX_SATURATION)
    ).astype(np.uint8) * 255
    pill = cv2.morphologyEx(
        pill, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)
    )
    contours, _ = cv2.findContours(
        pill, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )
    if not contours:
        return _resize_to_height(cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY), out_height)

    blob = max(contours, key=cv2.contourArea)
    if cv2.contourArea(blob) < TIGHT_CROP_MIN_PILL_AREA:
        return _resize_to_height(cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY), out_height)

    x, y, width, height = cv2.boundingRect(blob)
    gray = cv2.cvtColor(roi[y:y + height, x:x + width], cv2.COLOR_BGR2GRAY)
    _, ink = cv2.threshold(
        gray, 0, 255, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU
    )
    rows, columns = np.where(ink > 0)
    if columns.size < 5:
        return _resize_to_height(gray, out_height)

    padding = 2
    crop = gray[
        max(0, rows.min() - padding):rows.max() + padding + 1,
        max(0, columns.min() - padding):columns.max() + padding + 1,
    ]
    if crop.size == 0:
        return _resize_to_height(gray, out_height)
    return _resize_to_height(crop, out_height)


def _rapidocr_text(output):
    texts = getattr(output, "txts", None)
    if not texts:
        return ""
    return clean_engine_text("".join(texts))


def _mean_confidence(scores):
    values = [float(score) for score in (scores or []) if score is not None]
    return sum(values) / len(values) if values else None


def get_rapidocr_engine():
    if "rapidocr" not in _engines:
        from rapidocr import RapidOCR

        # RapidOCR re-applies its config log level on construction and logs
        # every model file it validates plus an expected "detection result is
        # empty" warning for each tight crop, which buries the runner's output.
        _engines["rapidocr"] = RapidOCR(params={"Global.log_level": "error"})
    return _engines["rapidocr"]


def get_rapidocr_rec_engine():
    """Returns a RapidOCR instance configured for recognition only.

    Uses a separate cache entry from :func:`get_rapidocr_engine` so neither the
    PP-OCRv6 detector nor the angle classifier is loaded or mutated across
    cells.
    """
    if "rapidocr-rec" not in _engines:
        from rapidocr import RapidOCR

        _engines["rapidocr-rec"] = RapidOCR(
            params={
                "Global.log_level": "error",
                "Global.use_det": False,
                "Global.use_cls": False,
                "Global.use_rec": True,
            }
        )
    return _engines["rapidocr-rec"]


def build_rapidocr_recognizer(with_confidence=False):
    def read(image):
        engine = get_rapidocr_engine()
        output = engine(image)
        text = _rapidocr_text(output)
        if text:
            return text, _mean_confidence(getattr(output, "scores", None))
        output = engine(image, use_det=False, use_cls=False, use_rec=True)
        return _rapidocr_text(output), _mean_confidence(getattr(output, "scores", None))

    if not with_confidence:
        return lambda image: read(image)[0]

    def recognize(image):
        return read(image)

    return recognize


def build_rapidocr_rec_recognizer(with_confidence=False):
    """Recognition-only RapidOCR reader (PP-OCRv6 rec only; det and cls off)."""

    def read(image):
        engine = get_rapidocr_rec_engine()
        output = engine(image, use_det=False, use_cls=False, use_rec=True)
        return _rapidocr_text(output), _mean_confidence(getattr(output, "scores", None))

    if not with_confidence:
        return lambda image: read(image)[0]

    def recognize(image):
        return read(image)

    return recognize


def get_easyocr_rec_reader():
    """Returns an EasyOCR reader with CRAFT text detection disabled.

    Experiment-only: the shipped counter uses RapidOCR and has no torch
    dependency, so this path is used by the OCR matrix, not by production.
    """
    if "easyocr-rec" not in _engines:
        import easyocr

        # Recorded CPU-only; the counter no longer exposes a USE_GPU switch.
        _engines["easyocr-rec"] = easyocr.Reader(
            ["en"], gpu=False, detector=False
        )
    return _engines["easyocr-rec"]


def build_easyocr_rec_recognizer(with_confidence=False):
    """Recognition-only EasyOCR reader (CRNN + CTC only; CRAFT detector off)."""

    def read(image):
        import cube_counter as cc

        reader = get_easyocr_rec_reader()
        rgb = ensure_rgb(image)
        results = reader.recognize(
            rgb,
            allowlist=cc.OCR_ALLOWLIST,
            detail=1,
        )
        text = clean_engine_text("".join(item[1] for item in results))
        confidence = _mean_confidence(item[2] for item in results)
        return text, confidence

    if not with_confidence:
        return lambda image: read(image)[0]

    def recognize(image):
        return read(image)

    return recognize


def get_onnxtr_recognition_predictor(arch=ONNXTR_REC_ARCH):
    key = ("onnxtr-rec", arch)
    if key not in _engines:
        from onnxtr.models import recognition_predictor

        _engines[key] = recognition_predictor(arch=arch)
    return _engines[key]


def build_onnxtr_recognizer(rec_arch=ONNXTR_REC_ARCH, with_confidence=False):
    """Recognition-only OnnxTR reader.

    The DB text detectors in OnnxTR need surrounding context: on the wide
    preprocessed pill crops they find one box covering several slots, and on
    tight digit crops they return junk boxes ("-", "C C"). Every crop here
    holds exactly one quantity line, so the recognizer alone is both more
    accurate and cheaper.
    """

    def read(image):
        rgb = np.ascontiguousarray(ensure_rgb(image))
        results = get_onnxtr_recognition_predictor(rec_arch)([rgb])
        text = clean_engine_text("".join(text for text, _confidence in results))
        return text, _mean_confidence(confidence for _text, confidence in results)

    if not with_confidence:
        return lambda image: read(image)[0]

    def recognize(image):
        return read(image)

    return recognize


def get_smoldocling():
    if "smoldocling" not in _engines:
        import torch
        from transformers import AutoModelForImageTextToText, AutoProcessor

        processor = AutoProcessor.from_pretrained(SMOLDOCLING_MODEL_ID)
        # dtype=float32 keeps this CPU-only friendly; there is no working GPU.
        model = AutoModelForImageTextToText.from_pretrained(
            SMOLDOCLING_MODEL_ID, dtype=torch.float32
        ).eval()
        _engines["smoldocling"] = (processor, model)
    return _engines["smoldocling"]


def build_smoldocling_recognizer(prompt=SMOLDOCLING_PROMPT,
                                 max_new_tokens=SMOLDOCLING_MAX_NEW_TOKENS,
                                 with_confidence=False):
    def generate(image, collect_scores):
        import torch
        from PIL import Image

        processor, model = get_smoldocling()
        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "image"},
                    {"type": "text", "text": prompt},
                ],
            }
        ]
        chat = processor.apply_chat_template(messages, add_generation_prompt=True)
        inputs = processor(
            text=chat,
            images=[Image.fromarray(ensure_rgb(image))],
            return_tensors="pt",
        )
        generation_kwargs = {
            "max_new_tokens": max_new_tokens,
            "do_sample": False,
        }
        if collect_scores:
            generation_kwargs.update(
                return_dict_in_generate=True, output_scores=True
            )
        with torch.no_grad():
            generated = model.generate(**inputs, **generation_kwargs)
        if collect_scores:
            completion = generated.sequences[0, inputs["input_ids"].shape[1]:]
        else:
            completion = generated[0, inputs["input_ids"].shape[1]:]
        text = processor.tokenizer.decode(
            completion.tolist(), skip_special_tokens=False
        )
        confidence = None
        if collect_scores:
            # Greedy decoding makes the per-step max softmax a usable
            # confidence: the score attached to each emitted token.
            confidence = _mean_confidence(
                float(torch.softmax(step, dim=-1).max())
                for step in getattr(generated, "scores", ())
            )
        return clean_engine_text(text), confidence

    if not with_confidence:
        return lambda image: generate(image, collect_scores=False)[0]

    def recognize(image):
        return generate(image, collect_scores=True)

    return recognize


ENGINE_FACTORIES = {
    "easyocr-rec": build_easyocr_rec_recognizer,
    "rapidocr": build_rapidocr_recognizer,
    "rapidocr-rec": build_rapidocr_rec_recognizer,
    "onnxtr": build_onnxtr_recognizer,
    "smoldocling": build_smoldocling_recognizer,
}


def build_engine_recognizer(engine, with_confidence=False):
    """Builds an engine recognizer, optionally returning ``(text, confidence)``.

    Every adapter exposes ``read(image) -> (text, confidence)`` internally; the
    factory's ``with_confidence`` switch decides which one is returned, so the
    default recognizers stay plain ``recognize(image) -> str`` callables.
    """
    return ENGINE_FACTORIES[engine](with_confidence=with_confidence)
