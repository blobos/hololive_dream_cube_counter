import cv2
import numpy as np

import cube_counter as cc


def test_ocr_slot_quantity_accepts_experiment_preprocessor_and_recognizer(monkeypatch):
    source = np.zeros((24, 60, 3), dtype=np.uint8)
    processed = np.full((8, 20), 255, dtype=np.uint8)
    received = {}

    def preprocess(img, slot_index, num_slots):
        received["crop"] = (img, slot_index, num_slots)
        return processed

    def recognize(img):
        received["processed"] = img
        return "4.1K"

    def fail_if_ocr_reader_is_loaded():
        raise AssertionError("the injected recognizer should bypass the built-in OCR reader")

    monkeypatch.setattr(cc, "get_reader", fail_if_ocr_reader_is_loaded)

    count, text, actual_processed = cc.ocr_slot_quantity(
        source,
        1,
        num_slots=3,
        ocr_recognizer=recognize,
        ocr_preprocessor=preprocess,
    )

    crop, slot_index, num_slots = received["crop"]
    assert crop is source
    assert (slot_index, num_slots) == (1, 3)
    assert received["processed"] is processed
    assert (count, text, actual_processed) == (4100, "4.1K", processed)


def test_count_gems_passes_experiment_hooks_to_ocr_stage(tmp_path, monkeypatch):
    image = np.zeros((225, 1194, 3), dtype=np.uint8)
    path = tmp_path / "strip.png"
    assert cv2.imwrite(str(path), image)
    recognizer = lambda _image: "12"
    preprocessor = lambda img, _slot, _count: img
    received = {}

    monkeypatch.setattr(cc, "find_occupied_slots", lambda _img: [])

    def fake_ocr_all_slots(img, slots, debug_dir=None, tag="",
                           ocr_recognizer=None, ocr_preprocessor=None):
        received["hooks"] = (ocr_recognizer, ocr_preprocessor)
        return slots

    monkeypatch.setattr(cc, "ocr_all_slots", fake_ocr_all_slots)

    cc.count_gems(
        str(path),
        crop_box=None,
        ocr_recognizer=recognizer,
        ocr_preprocessor=preprocessor,
    )

    assert received["hooks"] == (recognizer, preprocessor)
