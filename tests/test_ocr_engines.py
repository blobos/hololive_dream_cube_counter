from contextlib import nullcontext
from types import SimpleNamespace

import cv2
import numpy as np
import pytest

import cube_counter as cc
import experiments.experiment_scripts.ocr_engines as ocr_engines
import experiments.experiment_scripts.run_counter_experiments as runner


@pytest.fixture(autouse=True)
def clear_engine_cache():
    ocr_engines.reset_engine_cache()
    yield
    ocr_engines.reset_engine_cache()


def make_pill_strip(quantities, slot_shape=(225, 199, 3)):
    """Builds a strip whose slots carry a white pill with dark digits."""
    height, width, channels = slot_shape
    strip = np.full((height, width * len(quantities), channels), 20, np.uint8)
    for index, text in enumerate(quantities):
        left = index * width
        cv2.rectangle(
            strip,
            (left + 20, height - 60),
            (left + width - 20, height - 8),
            (245, 245, 245),
            -1,
        )
        cv2.putText(
            strip,
            text,
            (left + 32, height - 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (25, 25, 25),
            2,
            cv2.LINE_AA,
        )
    return strip


def test_clean_engine_text_strips_markup_and_normalises_space():
    assert ocr_engines.clean_engine_text(" 100.<end_of_utterance>") == "100."
    assert ocr_engines.clean_engine_text("<ocr> 1 K </ocr>") == "1 K"
    assert ocr_engines.clean_engine_text(None) == ""
    assert ocr_engines.clean_engine_text("   ") == ""


def test_ensure_rgb_expands_gray_and_drops_the_alpha_channel():
    gray = np.full((4, 6), 7, np.uint8)
    assert ocr_engines.ensure_rgb(gray).shape == (4, 6, 3)

    bgra = np.zeros((4, 6, 4), np.uint8)
    bgra[:, :, :3] = (10, 20, 30)
    rgb = ocr_engines.ensure_rgb(bgra)
    assert rgb.shape == (4, 6, 3)
    assert tuple(rgb[0, 0]) == (30, 20, 10)

    rgb_in = np.zeros((4, 6, 3), np.uint8)
    assert ocr_engines.ensure_rgb(rgb_in) is rgb_in


def test_tight_text_crop_isolates_digits_from_the_pill_band():
    strip = make_pill_strip(["100"], slot_shape=(225, 199, 3))

    crop = ocr_engines.tight_text_crop(strip, 0, num_slots=1)

    assert crop.ndim == 2
    assert crop.shape[0] == ocr_engines.TIGHT_CROP_HEIGHT
    # A tight crop of the digits is far smaller than the 162 x 139 pill band.
    assert crop.shape[1] < 120
    assert crop.min() < 80
    assert crop.max() > 150


def test_tight_text_crop_falls_back_to_the_band_without_a_pill():
    dark = np.full((225, 199, 3), 20, np.uint8)

    crop = ocr_engines.tight_text_crop(dark, 0, num_slots=1)

    assert crop.ndim == 2
    assert crop.shape[0] == ocr_engines.TIGHT_CROP_HEIGHT


def test_slot_text_roi_validates_its_inputs():
    strip = np.zeros((225, 600, 3), np.uint8)

    with pytest.raises(ValueError, match="positive"):
        ocr_engines.slot_text_roi(strip, 0, 0, 0.72, 0.15)
    with pytest.raises(ValueError, match="top fraction"):
        ocr_engines.slot_text_roi(strip, 0, 6, 1.0, 0.15)
    with pytest.raises(ValueError, match="trim fraction"):
        ocr_engines.slot_text_roi(strip, 0, 6, 0.72, 0.5)
    with pytest.raises(ValueError, match="outside"):
        ocr_engines.slot_text_roi(strip, 6, 6, 0.72, 0.15)
    with pytest.raises(ValueError, match="too narrow"):
        ocr_engines.slot_text_roi(strip, 0, 601, 0.72, 0.15)


def test_rapidocr_recognizer_uses_detection_then_falls_back_to_recognition(
        monkeypatch):
    calls = []

    class FakeEngine:
        def __call__(self, img, **kwargs):
            calls.append(kwargs)
            return SimpleNamespace(txts=None if not kwargs else ("100",))

    monkeypatch.setattr(ocr_engines, "get_rapidocr_engine", lambda: FakeEngine())

    assert ocr_engines.build_rapidocr_recognizer()(np.zeros((8, 20), np.uint8)) == "100"
    assert calls == [
        {},
        {"use_det": False, "use_cls": False, "use_rec": True},
    ]


def test_rapidocr_recognizer_returns_the_detected_text_directly(monkeypatch):
    calls = []

    class FakeEngine:
        def __call__(self, img, **kwargs):
            calls.append(kwargs)
            return SimpleNamespace(txts=("1", "K"))

    monkeypatch.setattr(ocr_engines, "get_rapidocr_engine", lambda: FakeEngine())

    assert ocr_engines.build_rapidocr_recognizer()(np.zeros((8, 20), np.uint8)) == "1K"
    assert calls == [{}]


def test_rapidocr_rec_recognizer_skips_detection_and_cls(monkeypatch):
    calls = []

    class FakeEngine:
        def __call__(self, img, **kwargs):
            calls.append(kwargs)
            return SimpleNamespace(txts=("4.1K",), scores=(0.95,))

    monkeypatch.setattr(ocr_engines, "get_rapidocr_rec_engine", lambda: FakeEngine())

    recognize = ocr_engines.build_engine_recognizer("rapidocr-rec", with_confidence=True)
    text, confidence = recognize(np.zeros((8, 20), np.uint8))

    assert text == "4.1K"
    assert confidence == pytest.approx(0.95)
    assert calls == [{"use_det": False, "use_cls": False, "use_rec": True}]


def test_easyocr_rec_recognizer_calls_recognize_without_detector(monkeypatch):
    calls = []

    class FakeReader:
        def readtext(self, *args, **kwargs):
            raise AssertionError("easyocr-rec must not invoke CRAFT readtext()")

        def recognize(self, image, allowlist=None, detail=0):
            calls.append((image.shape, allowlist, detail))
            return [([[0, 0], [20, 0], [20, 8], [0, 8]], "325", 0.88)]

    monkeypatch.setattr(ocr_engines, "get_easyocr_rec_reader", lambda: FakeReader())

    recognize = ocr_engines.build_engine_recognizer("easyocr-rec", with_confidence=True)
    text, confidence = recognize(np.zeros((8, 20), np.uint8))

    assert text == "325"
    assert confidence == pytest.approx(0.88)
    assert calls == [((8, 20, 3), cc.OCR_ALLOWLIST, 1)]

    plain = ocr_engines.build_easyocr_rec_recognizer()(np.zeros((8, 20), np.uint8))
    assert plain == "325"


def test_onnxtr_recognizer_is_recognition_only(monkeypatch):
    received = {}

    def fake_predictor(images):
        received["images"] = images
        return [("1.8K", 0.99)]

    monkeypatch.setattr(
        ocr_engines,
        "get_onnxtr_recognition_predictor",
        lambda *args, **kwargs: fake_predictor,
    )

    assert ocr_engines.build_onnxtr_recognizer()(np.full((8, 20), 9, np.uint8)) == "1.8K"

    (submitted,) = received["images"]
    assert submitted.shape == (8, 20, 3)
    assert submitted.flags["C_CONTIGUOUS"]


def test_onnxtr_adapter_never_builds_a_text_detector():
    source = (
        __import__("pathlib").Path(__file__).resolve().parents[1]
        / "experiments/experiment_scripts/ocr_engines.py"
    ).read_text(encoding="utf-8")

    assert "ocr_predictor" not in source
    assert "detection_predictor" not in source


def test_smoldocling_recognizer_prompts_for_the_number_and_cleans_markup(
        monkeypatch):
    prompts = []
    pixels = []

    class FakeCompletion:
        def tolist(self):
            return [7, 8]

    class FakeOutput:
        def __getitem__(self, key):
            return FakeCompletion()

    class FakeInputTensor:
        shape = (1, 3)

        def __getitem__(self, key):
            assert key == (slice(None), slice(3, None))
            return FakeCompletion()

    class FakeTokenizer:
        def decode(self, ids, skip_special_tokens=False):
            assert ids == [7, 8]
            return " 260.<end_of_utterance>"

    class FakeProcessor:
        tokenizer = FakeTokenizer()

        def apply_chat_template(self, messages, add_generation_prompt=False):
            assert add_generation_prompt is True
            content = messages[0]["content"]
            assert content[0] == {"type": "image"}
            prompts.append(content[1]["text"])
            return "chat"

        def __call__(self, text, images, return_tensors):
            assert (text, return_tensors) == ("chat", "pt")
            assert len(images) == 1
            return {"input_ids": FakeInputTensor()}

    class FakeModel:
        def generate(self, **kwargs):
            assert kwargs["do_sample"] is False
            assert kwargs["max_new_tokens"] == ocr_engines.SMOLDOCLING_MAX_NEW_TOKENS
            return FakeOutput()

    def fake_fromarray(array):
        pixels.append(array)
        return "pil-image"

    monkeypatch.setitem(
        __import__("sys").modules,
        "torch",
        SimpleNamespace(no_grad=nullcontext),
    )
    monkeypatch.setitem(
        __import__("sys").modules,
        "PIL",
        SimpleNamespace(Image=SimpleNamespace(fromarray=fake_fromarray)),
    )
    monkeypatch.setattr(
        ocr_engines,
        "get_smoldocling",
        lambda: (FakeProcessor(), FakeModel()),
    )

    recognize = ocr_engines.build_smoldocling_recognizer()

    assert recognize(np.zeros((8, 20), np.uint8)) == "260."
    assert prompts == [ocr_engines.SMOLDOCLING_PROMPT]
    assert pixels[0].shape == (8, 20, 3)


def test_every_alternative_engine_is_selectable_from_the_runner():
    for engine in ocr_engines.ENGINE_FACTORIES:
        options = runner.build_parser().parse_args([
            "--images", "images", "--engine", engine,
        ])
        assert options.engine == engine


def test_runner_builds_alternative_engines_through_the_adapter(monkeypatch):
    built = []

    def fake_factory():
        built.append("built")
        return "recognizer"

    monkeypatch.setitem(ocr_engines.ENGINE_FACTORIES, "rapidocr", fake_factory)
    options = runner.build_parser().parse_args([
        "--images", "images", "--engine", "rapidocr",
    ])

    assert runner.build_recognizer(options) == "recognizer"
    assert built == ["built"]


def test_runner_reports_missing_alternative_engine_dependencies(monkeypatch):
    def missing():
        raise ImportError("No module named 'rapidocr'")

    monkeypatch.setitem(ocr_engines.ENGINE_FACTORIES, "rapidocr", missing)
    options = runner.build_parser().parse_args([
        "--images", "images", "--engine", "rapidocr",
    ])

    with pytest.raises(RuntimeError, match="rapidocr engine needs"):
        runner.build_recognizer(options)


def test_runner_rejects_reader_mode_for_non_easyocr_engines(tmp_path):
    with pytest.raises(SystemExit):
        runner.main([
            "--images", str(tmp_path),
            "--engine", "onnxtr",
            "--reader-mode", "readtext",
        ])


def test_tight_preprocessing_matches_the_engine_helper():
    strip = make_pill_strip(["100"], slot_shape=(225, 199, 3))

    assert (
        cv2.norm(
            runner.preprocess_quantity_crop(strip, 0, 1, mode="tight"),
            ocr_engines.tight_text_crop(strip, 0, 1),
            cv2.NORM_INF,
        )
        == 0
    )


def test_alternative_engines_reach_the_counter_pipeline(monkeypatch):
    strip = make_pill_strip(["100"], slot_shape=(225, 199, 3))
    received = {}

    def recognize(image):
        received["shape"] = image.shape
        return "100"

    for engine in ocr_engines.ENGINE_FACTORIES:
        options = runner.build_parser().parse_args([
            "--images", "images", "--engine", engine, "--preprocess", "tight",
        ])
        monkeypatch.setitem(ocr_engines.ENGINE_FACTORIES, engine, lambda: recognize)

        count, text, _processed = cc.ocr_slot_quantity(
            strip,
            0,
            num_slots=1,
            ocr_recognizer=runner.build_recognizer(options),
            ocr_preprocessor=runner.build_preprocessor(options),
        )

        assert (count, text) == (100, "100")
        assert received["shape"][0] == ocr_engines.TIGHT_CROP_HEIGHT


def test_rapidocr_with_confidence_returns_text_and_mean_score(monkeypatch):
    class FakeEngine:
        def __call__(self, img, **kwargs):
            return SimpleNamespace(txts=("4.1K",), scores=(0.8, 0.6))

    monkeypatch.setattr(ocr_engines, "get_rapidocr_engine", lambda: FakeEngine())

    recognize = ocr_engines.build_engine_recognizer("rapidocr", with_confidence=True)
    text, confidence = recognize(np.zeros((8, 20), np.uint8))

    assert text == "4.1K"
    assert confidence == pytest.approx(0.7)


def test_onnxtr_with_confidence_averages_line_scores(monkeypatch):
    monkeypatch.setattr(
        ocr_engines,
        "get_onnxtr_recognition_predictor",
        lambda *args, **kwargs: lambda images: [("1.1K", 0.9)],
    )

    recognize = ocr_engines.build_engine_recognizer("onnxtr", with_confidence=True)
    text, confidence = recognize(np.zeros((8, 20), np.uint8))

    assert text == "1.1K"
    assert confidence == pytest.approx(0.9)


def test_default_engine_recognizers_still_return_plain_text(monkeypatch):
    monkeypatch.setattr(
        ocr_engines,
        "get_onnxtr_recognition_predictor",
        lambda *args, **kwargs: lambda images: [("260", 0.95)],
    )

    recognize = ocr_engines.build_onnxtr_recognizer()
    result = recognize(np.zeros((8, 20), np.uint8))

    assert result == "260"
    assert isinstance(result, str)


def test_mean_confidence_handles_missing_scores():
    assert ocr_engines._mean_confidence(None) is None
    assert ocr_engines._mean_confidence([]) is None
    assert ocr_engines._mean_confidence([0.5, None, 0.7]) == pytest.approx(0.6)
