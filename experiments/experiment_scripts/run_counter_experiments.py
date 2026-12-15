"""Compare experimental pipeline settings against the hand-labelled screenshots."""

import argparse
from contextlib import contextmanager
import json
from pathlib import Path
import shutil
import time

import cv2
import numpy as np

import cube_counter as cc
from experiments.experiment_scripts import (
    ocr_engines,
    ocr_scoring,
    panel_detection,
    row_counting,
)
from experiments.experiment_scripts.color_normalization import (
    apply_color_gains,
    normalize_from_pill_band,
)


CURRENT_COLOR_BOUNDS = cc.get_tuned_gem_bounds()
COLOR_BOUNDS = {
    "oct9-2019": {
        "blue": [([95, 80, 80], [125, 255, 255])],
        "green": [([40, 100, 100], [80, 255, 255])],
        "yellow": [([12, 150, 120], [28, 255, 255])],
        "red": [([0, 150, 100], [10, 255, 255])],
    },
    "red-wrap": {
        **CURRENT_COLOR_BOUNDS,
        "red": [
            *CURRENT_COLOR_BOUNDS["red"],
            ([0, 60, 80], [10, 255, 255]),
        ],
    },
}


def score_inventory(prediction, ground_truth):
    mismatches = {
        label: {
            "prediction": prediction.get(label, 0),
            "ground_truth": ground_truth.get(label, 0),
        }
        for label in sorted(prediction.keys() | ground_truth.keys())
        if prediction.get(label, 0) != ground_truth.get(label, 0)
    }
    return {
        "exact": not mismatches,
        "mismatched_labels": len(mismatches),
        "absolute_error": sum(
            abs(values["prediction"] - values["ground_truth"])
            for values in mismatches.values()
        ),
        "mismatches": mismatches,
    }


def execution_metrics(started_wall, started_cpu):
    elapsed = time.perf_counter() - started_wall
    cpu_seconds = time.process_time() - started_cpu
    return {
        "elapsed_seconds": round(elapsed, 3),
        "cpu_seconds": round(cpu_seconds, 3),
        "average_cpu_utilization_pct": (
            round(cpu_seconds / elapsed * 100, 1) if elapsed else None
        ),
    }


def scale_crop_box(crop_box, image_size, reference_size=(1920, 1080)):
    """Scale a reference crop to an image's (width, height), clipping to bounds."""
    width, height = image_size
    ref_width, ref_height = reference_size
    if min(width, height, ref_width, ref_height) <= 0:
        raise ValueError("Image and reference dimensions must be positive")

    left, top, right, bottom = crop_box
    if left < 0 or top < 0 or right <= left or bottom <= top:
        raise ValueError("Crop box must have non-negative, increasing coordinates")
    scaled = (
        round(left * width / ref_width),
        round(top * height / ref_height),
        round(right * width / ref_width),
        round(bottom * height / ref_height),
    )
    left, top, right, bottom = scaled
    result = (
        min(max(left, 0), width),
        min(max(top, 0), height),
        min(max(right, 0), width),
        min(max(bottom, 0), height),
    )
    if result[2] <= result[0] or result[3] <= result[1]:
        raise ValueError("Scaled crop box is empty")
    return result


def preprocess_quantity_crop(img_bgr, slot_index, num_slots, mode="current",
                             top_frac=cc.TEXT_ROI_TOP_FRAC,
                             trim_x_frac=cc.TEXT_ROI_TRIM_X_FRAC,
                             upscale=cc.OCR_UPSCALE):
    """Prepare a quantity ROI using a production or historical OCR variant."""
    if num_slots < 1:
        raise ValueError("Number of slots must be positive")
    if not 0 <= top_frac < 1 or not 0 <= trim_x_frac < 0.5 or upscale < 1:
        raise ValueError("Invalid OCR ROI parameters")
    if mode == "current" and (
        top_frac == cc.TEXT_ROI_TOP_FRAC
        and trim_x_frac == cc.TEXT_ROI_TRIM_X_FRAC
        and upscale == cc.OCR_UPSCALE
    ):
        return cc.preprocess_slot_text(img_bgr, slot_index, num_slots)
    if mode == "tight":
        # The tight crop normalises the digit height itself, so --upscale does
        # not apply to it.
        return ocr_engines.tight_text_crop(
            img_bgr,
            slot_index,
            num_slots,
            top_frac=top_frac,
            trim_x_frac=trim_x_frac,
        )
    if mode not in {"current", "gray", "otsu", "otsu-inverted", "red-otsu"}:
        raise ValueError(f"Unknown OCR preprocessing mode: {mode}")

    height, width = img_bgr.shape[:2]
    slot_width = width // num_slots
    if slot_width < 1:
        raise ValueError("Image is too narrow for the requested number of slots")
    roi = img_bgr[
        int(height * top_frac):,
        slot_index * slot_width:(slot_index + 1) * slot_width,
    ]
    pad_x = int(roi.shape[1] * trim_x_frac)
    if pad_x:
        roi = roi[:, pad_x:-pad_x]
    if roi.size == 0:
        raise ValueError("OCR ROI is empty")

    if mode == "current":
        roi = cv2.resize(
            roi, (0, 0), fx=upscale, fy=upscale, interpolation=cv2.INTER_CUBIC
        )
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        gray = cv2.normalize(gray, None, 0, 255, cv2.NORM_MINMAX)
        return cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)

    if mode == "red-otsu":
        gray = roi[:, :, 2]
    else:
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    gray = cv2.resize(
        gray, (0, 0), fx=upscale, fy=upscale, interpolation=cv2.INTER_CUBIC
    )

    if mode in {"otsu", "otsu-inverted", "red-otsu"}:
        threshold_mode = cv2.THRESH_BINARY
        if mode == "otsu-inverted":
            threshold_mode = cv2.THRESH_BINARY_INV
        _, gray = cv2.threshold(
            gray, 0, 255, threshold_mode | cv2.THRESH_OTSU
        )

    return gray


def resolve_crop_box(image_path, mode, crop_box, reference_size=(1920, 1080)):
    if mode == "none":
        return None
    if mode == "panel":
        image = cv2.imread(str(image_path))
        if image is None:
            raise FileNotFoundError(f"Could not read image: {image_path}")
        try:
            analysis = panel_detection.locate_items(image)
        except ValueError as exc:
            raise ValueError(
                f"Panel localization failed for {Path(image_path).name}: {exc}"
            ) from exc
        return analysis["crop_box"]
    left, top, right, bottom = crop_box
    if left < 0 or top < 0 or right <= left or bottom <= top:
        raise ValueError("Crop box must have non-negative, increasing coordinates")
    image = cv2.imread(str(image_path))
    if image is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")
    height, width = image.shape[:2]
    if (width, height) == (crop_box[2] - crop_box[0], crop_box[3] - crop_box[1]):
        return None
    if mode == "fixed":
        if right > width or bottom > height:
            raise ValueError(f"Crop box {crop_box} exceeds image size {(width, height)}")
        return crop_box
    if mode == "scaled":
        return scale_crop_box(crop_box, (width, height), reference_size)
    raise ValueError(f"Unknown crop mode: {mode}")


@contextmanager
def apply_counter_options(options, image_name=None):
    """Temporarily patch production strategy functions for one serial experiment."""
    color_normalization = getattr(options, "color_normalization", "none")
    if color_normalization not in {"none", "pill-neutral"}:
        raise ValueError(f"Unknown color normalization: {color_normalization}")
    if color_normalization == "pill-neutral" and options.detector != "color":
        raise ValueError("Pill normalization is available only with the color detector")

    names = (
        "DETECTOR",
        "get_tuned_gem_bounds",
        "find_occupied_slots",
        "apply_color_thresholds",
        "classify_size",
        "OCR_ALLOWLIST",
    )
    original = {name: getattr(cc, name) for name in names}
    original_apply_color_thresholds = original["apply_color_thresholds"]
    normalization_report = {}
    normalization_gains = None
    cc.DETECTOR = options.detector
    cc.OCR_ALLOWLIST = options.allowlist

    if options.detector == "clip":
        from experiments.experiment_scripts import clip_gems

        def detect_gems_by_clip(img_bgr, min_score=cc.TEMPLATE_MIN_SCORE,
                                num_slots=cc.NUM_SLOTS, verbose=False):
            return clip_gems.detect_gems_by_clip(
                img_bgr,
                min_score=getattr(options, "clip_min_score", clip_gems.DEFAULT_MIN_SCORE),
                num_slots=num_slots,
                verbose=verbose,
            )

        cc.detect_gems_by_template = detect_gems_by_clip
        # count_gems dispatches on DETECTOR == "template"; route CLIP through the
        # same branch so no production code path changes.
        cc.DETECTOR = "template"

    if options.color_bounds != "current":
        cc.get_tuned_gem_bounds = lambda: COLOR_BOUNDS[options.color_bounds]

    if options.occupancy == "color":
        def find_color_occupied_slots(img_bgr, num_slots=cc.NUM_SLOTS):
            gem_zone = img_bgr[:int(img_bgr.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)]
            masks = original_apply_color_thresholds(gem_zone)
            occupied = []
            for index in range(num_slots):
                coverage = max(
                    cv2.countNonZero(cc._slot_slice(mask, index, num_slots)) /
                    cc._slot_slice(mask, index, num_slots).size * 100
                    for mask in masks.values()
                )
                if coverage >= options.min_slot_pct:
                    occupied.append(index)
            return occupied

        cc.find_occupied_slots = find_color_occupied_slots

    if options.size_method == "area" or options.morphology not in {"current"}:
        def classify_experimental_size(slot_mask):
            filtered = slot_mask
            if options.morphology not in {"current", "none"}:
                operation, kernel_size = options.morphology.split("-")
                morph_op = {
                    "open": cv2.MORPH_OPEN,
                    "close": cv2.MORPH_CLOSE,
                }[operation]
                kernel = cv2.getStructuringElement(
                    cv2.MORPH_ELLIPSE, (int(kernel_size), int(kernel_size))
                )
                filtered = cv2.morphologyEx(slot_mask, morph_op, kernel)
            contours, _ = cv2.findContours(
                filtered, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
            )
            if not contours:
                return "small", 0.0
            blob = max(contours, key=cv2.contourArea)
            if options.size_method == "area":
                area = cv2.contourArea(blob)
                size = "small" if area < options.area_threshold else "big"
                return size, round(float(area), 2)
            solidity = cv2.contourArea(blob) / max(
                cv2.contourArea(cv2.convexHull(blob)), 1
            )
            size = "small" if solidity >= cc.SIZE_SOLIDITY_THRESHOLD else "big"
            return size, round(float(solidity), 2)

        cc.classify_size = classify_experimental_size

    if color_normalization == "pill-neutral":
        original_find_occupied_slots = cc.find_occupied_slots

        def find_normalized_occupied_slots(img_bgr, num_slots=cc.NUM_SLOTS):
            nonlocal normalization_gains
            try:
                corrected, report = normalize_from_pill_band(img_bgr)
            except ValueError as exc:
                image_label = f" in {image_name}" if image_name else ""
                raise RuntimeError(
                    f"Could not normalize color{image_label}: {exc}"
                ) from exc

            normalization_gains = report["gains"]
            normalization_report.update(report)
            return original_find_occupied_slots(corrected, num_slots=num_slots)

        def normalize_color_mask(img_bgr):
            if normalization_gains is None:
                raise RuntimeError(
                    "Color normalization must sample the quantity-pill band "
                    "before applying gem thresholds"
                )
            corrected = apply_color_gains(img_bgr, normalization_gains)
            return original_apply_color_thresholds(corrected)

        cc.find_occupied_slots = find_normalized_occupied_slots
        cc.apply_color_thresholds = normalize_color_mask

    try:
        yield normalization_report
    finally:
        for name, value in original.items():
            setattr(cc, name, value)


def build_preprocessor(options):
    if (
        options.preprocess == "current"
        and options.roi_top == cc.TEXT_ROI_TOP_FRAC
        and options.trim_x == cc.TEXT_ROI_TRIM_X_FRAC
        and options.upscale == cc.OCR_UPSCALE
    ):
        return None

    def preprocess(img_bgr, slot_index, num_slots):
        image = preprocess_quantity_crop(
            img_bgr,
            slot_index,
            num_slots,
            mode=options.preprocess,
            top_frac=options.roi_top,
            trim_x_frac=options.trim_x,
            upscale=options.upscale,
        )
        if options.engine == "easyocr" and image.ndim == 2:
            image = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
        return image

    return preprocess


def build_recognizer(options, with_confidence=False):
    engine = getattr(options, "engine", "easyocr")
    if engine == "tesseract":
        try:
            import pytesseract
        except ImportError as exc:
            raise RuntimeError(
                "Tesseract experiments need pytesseract and the Tesseract "
                "executable; see the experiment docs."
            ) from exc
        if shutil.which("tesseract") is None:
            raise RuntimeError(
                "Tesseract experiments need the Tesseract executable on PATH."
            )

        config = (
            f"--psm {options.psm} "
            f"-c tessedit_char_whitelist={options.allowlist}"
        )
        return lambda image: pytesseract.image_to_string(image, config=config)

    if engine in ocr_engines.ENGINE_FACTORIES:
        factory = ocr_engines.ENGINE_FACTORIES[engine]
        if with_confidence:
            try:
                return ocr_engines.build_engine_recognizer(
                    engine, with_confidence=True
                )
            except ImportError as exc:
                raise RuntimeError(
                    f"The {engine} engine needs its optional dependencies "
                    f"installed; see the experiment docs. ({exc})"
                ) from exc
        try:
            return factory()
        except ImportError as exc:
            raise RuntimeError(
                f"The {engine} engine needs its optional dependencies "
                f"installed; see the experiment docs. ({exc})"
            ) from exc

    if options.reader_mode == "production" and not with_confidence:
        return None

    reader = cc.get_reader()

    def recognize(image):
        if image.ndim == 2:
            image = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
        if options.reader_mode == "recognize":
                result = reader.recognize(image, allowlist=options.allowlist, detail=0)
        else:
            result = reader.readtext(
                image,
                    allowlist=options.allowlist,
                detail=0,
                text_threshold=0.5,
                low_text=0.3,
            )
        return "".join(result)

    return recognize


def build_parser():
    parser = argparse.ArgumentParser(
        description="Compare counter experiment settings to hand-labelled screenshots."
    )
    parser.add_argument("--images", type=Path, required=True,
                        help="Folder of screenshots or already-cropped strips")
    parser.add_argument(
        "--ground-truth",
        type=Path,
        default=Path("tests/fixtures/holocube_ground_truth.json"),
        help="Human-labelled ground-truth JSON",
    )
    parser.add_argument(
        "--engine",
        choices=("easyocr", "tesseract", *ocr_engines.ENGINE_FACTORIES),
        default="easyocr",
    )
    parser.add_argument(
        "--reader-mode",
        choices=("production", "readtext", "recognize"),
        default="production",
        help="EasyOCR mode; production uses the shipped readtext/fallback behavior",
    )
    parser.add_argument(
        "--preprocess",
        choices=(
            "current", "gray", "otsu", "otsu-inverted", "red-otsu", "tight",
        ),
        default="current",
    )
    parser.add_argument("--roi-top", type=float, default=cc.TEXT_ROI_TOP_FRAC)
    parser.add_argument("--trim-x", type=float, default=cc.TEXT_ROI_TRIM_X_FRAC)
    parser.add_argument("--upscale", type=int, default=cc.OCR_UPSCALE)
    parser.add_argument("--psm", type=int, default=7,
                        help="Tesseract page segmentation mode")
    parser.add_argument("--allowlist", default=cc.OCR_ALLOWLIST,
                        help="OCR characters to allow; use I/l candidates if testing Tesseract")
    parser.add_argument("--crop-mode",
                        choices=("fixed", "scaled", "none", "panel"),
                        default="fixed")
    parser.add_argument("--row-aware", action="store_true",
                        help="Count each quantity-pill row separately for "
                             "multi-row dialogs; works with --crop-mode "
                             "panel, fixed or none")
    parser.add_argument("--crop-box", nargs=4, type=int, default=cc.CROP_BOX,
                        metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"))
    parser.add_argument("--reference-size", nargs=2, type=int, default=(1920, 1080),
                        metavar=("WIDTH", "HEIGHT"))
    parser.add_argument("--detector", choices=("color", "template", "clip"), default="color")
    parser.add_argument(
        "--clip-min-score",
        type=float,
        default=0.0,
        help="Minimum CLIP label probability to accept a slot (0 keeps every slot)",
    )
    parser.add_argument(
        "--color-normalization",
        choices=("none", "pill-neutral"),
        default="none",
        help="experimental BGR white balance from the cropped quantity-pill band",
    )
    parser.add_argument("--occupancy", choices=("pill", "color"), default="pill")
    parser.add_argument("--color-bounds",
                        choices=("current", "oct9-2019", "red-wrap"), default="current")
    parser.add_argument("--min-slot-pct", type=float, default=cc.MIN_SLOT_PCT)
    parser.add_argument("--size-method", choices=("solidity", "area"), default="solidity")
    parser.add_argument("--area-threshold", type=float, default=400)
    parser.add_argument(
        "--morphology",
        choices=("current", "none", "open-3", "open-5", "close-3", "close-5", "close-7"),
        default="current",
    )
    parser.add_argument("--output", type=Path,
                        help="Optional path to save the complete results as JSON")
    parser.add_argument(
        "--ocr-only",
        action="store_true",
        help="Score the OCR stage per slot instead of the gem inventory; "
             "works with easyocr, rapidocr, onnxtr and smoldocling (not Tesseract)",
    )
    parser.add_argument(
        "--slot-ground-truth",
        type=Path,
        default=ocr_scoring.DEFAULT_SLOT_GROUND_TRUTH,
        help="Per-slot text ground truth JSON used by --ocr-only",
    )
    parser.add_argument("--verbose", action="store_true",
                        help="Print each image's quantity mismatches")
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Only score the first N ground-truth images (0 = all); for smoke tests",
    )
    return parser


def run_experiment(options):
    ground_truth_data = json.loads(options.ground_truth.read_text(encoding="utf-8"))
    image_paths = cc.find_images(str(options.images))
    by_name = {}
    for image_path in image_paths:
        name = Path(image_path).name
        if name in by_name:
            raise ValueError(f"Duplicate image filename in --images: {name}")
        by_name[name] = image_path

    ground_truth_by_image = ground_truth_data["per_image"]
    missing = sorted(set(ground_truth_by_image) - by_name.keys())
    if missing:
        raise FileNotFoundError(
            f"{len(missing)} ground-truth image(s) are missing from {options.images}: "
            + ", ".join(missing[:5])
        )

    started = time.perf_counter()
    cpu_started = time.process_time()
    recognizer = build_recognizer(options)
    preprocessor = build_preprocessor(options)
    row_aware = getattr(options, "row_aware", False)
    limit = getattr(options, "limit", 0) or 0
    results = []
    for position, (name, ground_truth_inventory) in enumerate(
            ground_truth_by_image.items()):
        if limit and position >= limit:
            break
        image_path = by_name[name]
        if row_aware:
            crop_box = None
        else:
            crop_box = resolve_crop_box(
                image_path,
                options.crop_mode,
                tuple(options.crop_box),
                tuple(options.reference_size),
            )
        with apply_counter_options(options, image_name=name) as normalization_report:
            if row_aware:
                _slots, prediction_inventory = row_counting.count_gems_row_aware(
                    image_path,
                    min_pct_threshold=options.min_slot_pct,
                    ocr_recognizer=recognizer,
                    ocr_preprocessor=preprocessor,
                    crop_mode=options.crop_mode,
                    crop_box=tuple(options.crop_box),
                )
            else:
                _slots, prediction_inventory = cc.count_gems(
                    image_path,
                    crop_box=crop_box,
                    min_pct_threshold=options.min_slot_pct,
                    ocr_recognizer=recognizer,
                    ocr_preprocessor=preprocessor,
                )
        result = {
            "image": name,
            "prediction": prediction_inventory,
            "ground_truth": ground_truth_inventory,
            "score": score_inventory(prediction_inventory, ground_truth_inventory),
        }
        if normalization_report:
            result["color_normalization"] = dict(normalization_report)
        results.append(result)

    summary = {
        "images": len(results),
        "exact_images": sum(result["score"]["exact"] for result in results),
        "image_accuracy_pct": round(
            100 * sum(result["score"]["exact"] for result in results) / len(results),
            1,
        ) if results else 0.0,
        "mismatched_labels": sum(
            result["score"]["mismatched_labels"] for result in results
        ),
        "absolute_error": sum(
            result["score"]["absolute_error"] for result in results
        ),
        **execution_metrics(started, cpu_started),
    }
    return {
        "options": {
            key: str(value) if isinstance(value, Path) else value
            for key, value in vars(options).items()
        },
        "summary": summary,
        "results": results,
    }


def run_ocr_only(options):
    """Scores the OCR stage per slot against per-slot text ground truth.

    Unlike :func:`run_experiment` this never builds a gem inventory. It walks
    each image, runs production detection to find the occupied slots, reads
    every slot's quantity crop and records the raw text, the parsed quantity and
    the engine's confidence. Detection is only used to locate slots; its result
    is not scored here, so an OCR mistake cannot hide behind a detection win.
    """
    slot_truth_data = json.loads(
        options.slot_ground_truth.read_text(encoding="utf-8")
    )
    slot_ground_truth = slot_truth_data["per_image"]

    image_paths = cc.find_images(str(options.images))
    by_name = {}
    for image_path in image_paths:
        name = Path(image_path).name
        if name in by_name:
            raise ValueError(f"Duplicate image filename in --images: {name}")
        by_name[name] = image_path

    missing = sorted(set(slot_ground_truth) - by_name.keys())
    if missing:
        raise FileNotFoundError(
            f"{len(missing)} slot-ground-truth image(s) are missing from "
            f"{options.images}: " + ", ".join(missing[:5])
        )

    limit = getattr(options, "limit", 0) or 0
    started = time.perf_counter()
    cpu_started = time.process_time()
    recognizer = build_recognizer(options, with_confidence=True)
    preprocessor = build_preprocessor(options)
    results = []
    skipped_unreviewed = []
    for position, (name, truth) in enumerate(slot_ground_truth.items()):
        if limit and position >= limit:
            break
        if not truth.get("reviewed", False):
            # A draft entry's quantities are unverified; scoring against them
            # would invent failures, so it is reported rather than scored.
            skipped_unreviewed.append(name)
            continue
        image_path = by_name[name]
        crop_box = resolve_crop_box(
            image_path,
            options.crop_mode,
            tuple(options.crop_box),
            tuple(options.reference_size),
        )
        img = cv2.imread(str(image_path))
        if img is None:
            raise FileNotFoundError(f"Could not read image: {image_path}")
        if crop_box is not None:
            left, top, right, bottom = crop_box
            img = img[top:bottom, left:right]

        expected_slots = truth.get("slots", {})
        with apply_counter_options(options, image_name=name):
            labels, _occupied, _dropped = ocr_scoring.detect_slot_labels(
                img, min_slot_pct=options.min_slot_pct
            )
            slots = {}
            for slot_index, label in sorted(labels.items()):
                text, confidence = _read_slot(
                    img, slot_index, recognizer, preprocessor
                )
                slots[str(slot_index)] = {
                    "label": label,
                    "text": text,
                    "quantity": cc.parse_quantity(text),
                    "confidence": confidence,
                }

        results.append({
            "image": name,
            "ground_truth": expected_slots,
            "slots": slots,
        })

    ocr_summary, failures = ocr_scoring.score_ocr_slots(results, slot_ground_truth)
    execution = execution_metrics(started, cpu_started)
    summary = {
        "images": len(results),
        "skipped_unreviewed": skipped_unreviewed,
        **ocr_summary,
        **execution,
        "seconds_per_slot": (
            round(execution["elapsed_seconds"] / ocr_summary["scored_slots"], 4)
            if ocr_summary["scored_slots"] else None
        ),
    }
    return {
        "options": {
            key: str(value) if isinstance(value, Path) else value
            for key, value in vars(options).items()
        },
        "mode": "ocr-only",
        "summary": summary,
        "failures": failures,
        "results": results,
    }


def _read_slot(img, slot_index, recognizer, preprocessor):
    """Reads one slot with the confidence-returning recognizer.

    Returns ``(text, confidence)``. The recognizer built for OCR-only mode
    returns a ``(text, confidence)`` tuple; a plain recognizer that returns only
    text is accepted for tests' injected stubs.
    """
    processed = (
        cc.preprocess_slot_text(img, slot_index, cc.NUM_SLOTS)
        if preprocessor is None
        else preprocessor(img, slot_index, cc.NUM_SLOTS)
    )
    output = recognizer(processed)
    if isinstance(output, tuple):
        return output[0], output[1]
    return output, None


def main(argv=None):
    parser = build_parser()
    options = parser.parse_args(argv)
    if not 0 <= options.roi_top < 1:
        parser.error("--roi-top must be in [0, 1)")
    if not 0 <= options.trim_x < 0.5:
        parser.error("--trim-x must be in [0, 0.5)")
    if options.upscale < 1 or options.psm < 1:
        parser.error("--upscale and --psm must be positive")
    if not 0 <= options.min_slot_pct <= 100:
        parser.error("--min-slot-pct must be between 0 and 100")
    if options.area_threshold < 0:
        parser.error("--area-threshold must be non-negative")
    if options.limit < 0:
        parser.error("--limit must be non-negative")
    if not options.allowlist or any(char.isspace() for char in options.allowlist):
        parser.error("--allowlist must be non-empty and contain no spaces")
    if min(options.reference_size) <= 0:
        parser.error("--reference-size values must be positive")
    if options.engine != "easyocr" and options.reader_mode != "production":
        parser.error("--reader-mode only applies to EasyOCR")
    if options.color_normalization != "none" and options.detector != "color":
        parser.error("--color-normalization requires --detector color")
    if options.row_aware and options.crop_mode not in {"panel", "fixed", "none"}:
        parser.error("--row-aware requires --crop-mode panel, fixed or none")
    if options.row_aware and options.detector != "color":
        parser.error("--row-aware supports only --detector color")
    if options.row_aware and options.color_normalization != "none":
        parser.error("--row-aware requires --color-normalization none")
    if options.ocr_only:
        if options.engine == "tesseract":
            parser.error("--ocr-only does not support Tesseract")
        if options.row_aware:
            parser.error("--ocr-only scores single-row crop(s)")

    if options.ocr_only:
        try:
            report = run_ocr_only(options)
        except RuntimeError as exc:
            parser.error(str(exc))
        summary = report["summary"]
        print(
            f"{summary['text_exact']}/{summary['scored_slots']} exact slot texts "
            f"({summary['text_accuracy_pct']}%); "
            f"{summary['quantity_exact']}/{summary['scored_slots']} exact slot "
            f"quantities ({summary['quantity_accuracy_pct']}%); "
            f"{summary['parse_ok']}/{summary['scored_slots']} parseable; "
            f"{summary['elapsed_seconds']}s"
        )
        if options.verbose:
            for failure in report["failures"]:
                print(
                    f"  {failure['image']} slot {failure['slot']} "
                    f"({failure['label']}): expected {failure['expected_text']!r}, "
                    f"read {failure['raw_text']!r}"
                )
        if options.output:
            options.output.parent.mkdir(parents=True, exist_ok=True)
            options.output.write_text(
                json.dumps(report, indent=2), encoding="utf-8"
            )
            print(f"Results saved to {options.output}")
        return report

    try:
        report = run_experiment(options)
    except RuntimeError as exc:
        parser.error(str(exc))

    summary = report["summary"]
    print(
        f"{summary['exact_images']}/{summary['images']} exact images "
        f"({summary['image_accuracy_pct']}%); "
        f"{summary['mismatched_labels']} mismatched labels; "
        f"absolute quantity error {summary['absolute_error']}; "
        f"{summary['elapsed_seconds']}s"
    )
    if options.verbose:
        for result in report["results"]:
            if result["score"]["mismatches"]:
                print(f"  {result['image']}: {result['score']['mismatches']}")

    if options.output:
        options.output.parent.mkdir(parents=True, exist_ok=True)
        options.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"Results saved to {options.output}")


if __name__ == "__main__":
    main()
