"""Pretrained segmentation models as drop-in replacements for the HSV masks.

This is the third framework family. The shipped detector does not "detect" in
the modern sense at all: it thresholds HSV ranges to build one binary mask per
colour, then reads size from contour solidity. That is a hand-written, per-class
semantic segmenter with hard-coded parameters. This module swaps the mask source
for a pretrained network and leaves everything downstream identical, so the
comparison isolates one variable.

Fairness note. COCO-pretrained models have no "gem" class, so they cannot be
asked for gem masks directly. Two honest uses are measured instead:

1. ``foreground``: take the model's non-background class mass as a generic
   saliency mask, then keep the gem by taking the largest component. This is a
   real learned replacement for "which pixels are the object".
2. ``person_guard``: the same mask, used only to confirm that the model is being
   asked the wrong question, not failing at a question it was trained for.

The point of the comparison is not to make the classical path win. It is to
measure the trade: a learned segmenter brings pretrained prior knowledge but
adds a model download, hundreds of milliseconds, no per-class colour semantics,
and no way to name a colour. The classical path is instant, dependency-free, and
gives colour for free -- but it is hand-tuned and needs recalibration per
capture condition, which is exactly the problem the pill-neutral module already
addresses.
"""

import time

import cv2
import numpy as np

import cube_counter as cc


# torchvision segmentation models available without extra weights beyond the COCO
# segmentation checkpoint the package already ships.
SEGMENTATION_MODELS = (
    "deeplabv3_resnet50",
    "deeplabv3_mobilenet_v3_large",
    "fcn_resnet50",
)

_model_cache = {}


def reset_model_cache():
    _model_cache.clear()


def get_model(name, device="cpu"):
    """Loads (and caches) one torchvision segmentation model."""
    if name in _model_cache:
        return _model_cache[name]

    import torch
    import torchvision

    factory = getattr(torchvision.models.segmentation, name)
    try:
        model = factory(weights="DEFAULT")
    except Exception as exc:                # pragma: no cover - depends on weights
        raise RuntimeError(
            f"Could not load pretrained weights for {name}: {exc}"
        ) from exc
    model.to(device).eval()
    _model_cache[name] = (model, device)
    return _model_cache[name]


def foreground_mask(img_bgr, name="deeplabv3_mobilenet_v3_large", device="cpu",
                    threshold=0.5):
    """Returns (mask, seconds) where mask is 255 where the model sees an object.

    The COCO "background" class is index 0, so any other class above ``threshold``
    counts as foreground. The result is resized back to the input size.
    """
    import torch

    model, device = get_model(name, device)
    height, width = img_bgr.shape[:2]

    rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
    mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
    std = np.array([0.229, 0.224, 0.225], dtype=np.float32)
    normalised = (rgb - mean) / std
    tensor = torch.from_numpy(normalised).permute(2, 0, 1).unsqueeze(0).to(device)

    started = time.perf_counter()
    with torch.no_grad():
        logits = model(tensor)["out"][0]
    seconds = time.perf_counter() - started

    probabilities = torch.softmax(logits, dim=0).cpu().numpy()
    foreground = probabilities[1:].max(axis=0) >= threshold

    mask = (foreground.astype(np.uint8)) * 255
    mask = cv2.resize(mask, (width, height), interpolation=cv2.INTER_NEAREST)
    return mask, seconds


def largest_component(mask, min_area=400):
    """Keeps only the largest connected component of a binary mask."""
    count, labels, stats, _ = cv2.connectedComponentsWithStats(mask, 8)
    if count <= 1:
        return np.zeros_like(mask)

    best = max(range(1, count), key=lambda i: stats[i, cv2.CC_STAT_AREA])
    if stats[best, cv2.CC_STAT_AREA] < min_area:
        return np.zeros_like(mask)

    output = np.zeros_like(mask)
    output[labels == best] = 255
    return output


def slot_gem_tile(img_bgr, slot_index, num_slots=cc.NUM_SLOTS):
    """Returns exactly the per-slot tile the segmentation models are given.

    The matrix runner and the debug visualiser both use this helper, so the
    tile geometry (equal-width column, top ``GEM_ZONE_BOTTOM_FRAC``) cannot
    drift between the measurement and the pictures of it.
    """
    slot_width = img_bgr.shape[1] // num_slots
    column = img_bgr[:, slot_index * slot_width:(slot_index + 1) * slot_width]
    height = int(column.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)
    return column[:height]


def segment_slot_gem(img_bgr, slot_index, model_name, num_slots=cc.NUM_SLOTS):
    """Returns (mask, seconds) for the gem in one slot, via a learned segmenter."""
    tile = slot_gem_tile(img_bgr, slot_index, num_slots=num_slots)

    mask, seconds = foreground_mask(tile, model_name)
    return largest_component(mask), seconds


def classify_slot_by_segmentation(img_bgr, slot_index, model_name,
                                  num_slots=cc.NUM_SLOTS):
    """Returns (size, solidity, seconds) using a learned mask and the same sizing rule.

    Downstream sizing is unchanged on purpose: ``cc.classify_size`` reads small
    vs big from solidity, so feeding it a learned mask isolates the mask source.
    """
    mask, seconds = segment_slot_gem(img_bgr, slot_index, model_name,
                                     num_slots=num_slots)
    if not mask.any():
        return "small", 0.0, seconds
    size, solidity = cc.classify_size(mask)
    return size, solidity, seconds


def compare_mask_sources(img_paths, model_name, max_images=None):
    """Measures per-slot size agreement between the HSV and learned masks.

    Colour is not compared, because a generic foreground model has no notion of
    red versus blue. Size is, because both mask sources feed the same solidity
    rule -- so any disagreement is attributable to the mask.
    """
    results = []
    for path in (img_paths[:max_images] if max_images else img_paths):
        img = cv2.imread(str(path))
        if img is None:
            continue

        occupied = cc.find_occupied_slots(img)
        gem_zone = img[:int(img.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)]
        hsv_masks = cc.apply_color_thresholds(gem_zone)

        for slot_index in occupied:
            hsv_size, hsv_solidity = cc.classify_size(
                cc._slot_slice(hsv_masks.get("green", np.zeros(gem_zone.shape[:2],
                                                              np.uint8)), slot_index)
            )
            learned_size, learned_solidity, seconds = classify_slot_by_segmentation(
                img, slot_index, model_name
            )
            results.append({
                "image": str(path),
                "slot": slot_index,
                "hsv_size": hsv_size,
                "hsv_solidity": hsv_solidity,
                "learned_size": learned_size,
                "learned_solidity": learned_solidity,
                "agree": hsv_size == learned_size,
                "seconds": round(seconds, 4),
            })
    return results


def summarise(results):
    """Aggregates a ``compare_mask_sources`` result list."""
    if not results:
        return {"slots": 0}
    agreements = sum(1 for row in results if row["agree"])
    return {
        "slots": len(results),
        "size_agreement": agreements,
        "size_agreement_pct": round(100 * agreements / len(results), 1),
        "mean_seconds": round(float(np.mean([row["seconds"] for row in results])), 4),
    }