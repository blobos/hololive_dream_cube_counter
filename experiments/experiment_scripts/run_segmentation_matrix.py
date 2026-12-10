"""Measure pretrained segmentation models against the hand-written HSV masks.

Produces the segmentation half of the framework comparison: for each candidate
model, how often it produces a usable gem mask at all, how fast it is, and --
where it does produce one -- whether the size it implies agrees with the shipped
solidity rule.

Run it to regenerate the table::

    python -m experiments.experiment_scripts.run_segmentation_matrix \
        --images experiments/experiment_files/cropped_output \
        --output experiments/experiment_files/experiments/segmentation_matrix.json
"""

import argparse
import json
from pathlib import Path

import cv2
import numpy as np

import cube_counter as cc
from experiments.experiment_scripts import segmentation_gems as sg


DEFAULT_MODELS = ("fcn_resnet50", "deeplabv3_mobilenet_v3_large")


def hsv_gem_mask_for_slot(gem_zone, slot_index):
    """Returns the HSV mask the shipped detector would use for one slot.

    The production detector picks the *dominant* colour per slot, so the
    comparison must do the same rather than always using one fixed colour.
    """
    masks = cc.apply_color_thresholds(gem_zone)
    best_name, best_mask = None, None
    for colour, mask in masks.items():
        slot = cc._slot_slice(mask, slot_index)
        if best_mask is None or cv2.countNonZero(slot) > cv2.countNonZero(best_mask):
            best_name, best_mask = colour, slot
    return best_name, best_mask


def evaluate_model(model_name, image_paths, threshold=0.5):
    """Returns per-slot rows for one segmentation model."""
    rows = []
    for path in image_paths:
        img = cv2.imread(str(path))
        if img is None:
            continue

        occupied = cc.find_occupied_slots(img)
        if not occupied:
            continue

        gem_zone = img[:int(img.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)]
        for slot_index in occupied:
            colour, hsv_slot_mask = hsv_gem_mask_for_slot(gem_zone, slot_index)
            hsv_pixels = int(cv2.countNonZero(hsv_slot_mask)) if hsv_slot_mask is not None else 0

            if hsv_pixels == 0:
                # The orb (and any slot the colour detector cannot name) has no
                # HSV mask, so there is nothing to compare the learned mask with.
                continue

            hsv_size, hsv_solidity = cc.classify_size(hsv_slot_mask)

            mask, seconds = sg.foreground_mask(
                img[:, slot_index * (img.shape[1] // cc.NUM_SLOTS):
                    (slot_index + 1) * (img.shape[1] // cc.NUM_SLOTS)
                ][:int(img.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)],
                model_name,
                threshold=threshold,
            )
            mask = sg.largest_component(mask)
            learned_pixels = int(cv2.countNonZero(mask))

            row = {
                "image": path.name,
                "slot": slot_index,
                "colour": colour,
                "hsv_pixels": hsv_pixels,
                "hsv_size": hsv_size,
                "hsv_solidity": hsv_solidity,
                "learned_pixels": learned_pixels,
                "seconds": round(seconds, 4),
            }
            if learned_pixels:
                learned_size, learned_solidity = cc.classify_size(mask)
                row["learned_size"] = learned_size
                row["learned_solidity"] = learned_solidity
                row["size_agrees"] = learned_size == hsv_size
            else:
                row["learned_size"] = None
                row["learned_solidity"] = None
                row["size_agrees"] = False
            rows.append(row)
    return rows


def summarise(rows):
    if not rows:
        return {"slots": 0}
    produced = [r for r in rows if r["learned_pixels"]]
    agreements = [r for r in produced if r["size_agrees"]]
    return {
        "slots": len(rows),
        "slots_with_a_mask": len(produced),
        "slots_with_a_mask_pct": round(100 * len(produced) / len(rows), 1),
        "size_agreement": len(agreements),
        "size_agreement_pct": round(100 * len(agreements) / len(rows), 1),
        "mean_seconds": round(float(np.mean([r["seconds"] for r in rows])), 4),
    }


def build_report(images_dir, models=DEFAULT_MODELS, threshold=0.5, limit=0):
    image_paths = sorted(Path(images_dir).glob("*.png"))
    if limit:
        image_paths = image_paths[:limit]

    results = {}
    for model_name in models:
        rows = evaluate_model(model_name, image_paths, threshold=threshold)
        results[model_name] = {"summary": summarise(rows), "rows": rows}
    return {
        "images_dir": str(images_dir),
        "threshold": threshold,
        "models": results,
    }


def _print_report(report):
    print(f"images: {report['images_dir']}")
    print(f"foreground threshold: {report['threshold']}")
    print()
    print("| Model | Slots compared | Produced a mask | Size agrees with HSV | s/slot |")
    print("|---|---|---|---|---|")
    for model_name, data in report["models"].items():
        s = data["summary"]
        print(f"| `{model_name}` | {s['slots']} | "
              f"{s['slots_with_a_mask']}/{s['slots']} ({s['slots_with_a_mask_pct']}%) | "
              f"{s['size_agreement']}/{s['slots']} ({s['size_agreement_pct']}%) | "
              f"{s['mean_seconds']} |")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Compare pretrained segmentation masks with the HSV masks."
    )
    parser.add_argument("--images",
                        default="experiments/experiment_files/cropped_output")
    parser.add_argument("--models", nargs="*", default=list(DEFAULT_MODELS))
    parser.add_argument("--threshold", type=float, default=0.5)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--output")
    args = parser.parse_args(argv)

    report = build_report(args.images, models=tuple(args.models),
                          threshold=args.threshold, limit=args.limit)
    if args.output:
        Path(args.output).write_text(json.dumps(report, indent=1) + "\n")
        print(f"wrote {args.output}\n")
    _print_report(report)
    return report


if __name__ == "__main__":
    main()