"""Fine-tune pretrained segmentation models on HSV pseudo-masks and evaluate.

Tests Option 2: fine-tune COCO-pretrained ``deeplabv3_mobilenet_v3_large`` and
``fcn_resnet50`` into binary foreground segmenters (cube vs. background) using
HSV masks from an image-level training split of the unfiltered 1080p cohort,
then evaluate on:

1. ``unfiltered_test``: held-out unfiltered 1080p images (no data leakage).
2. ``yellow_filter_pill_neutral``: pill-neutralized yellow-filter cohort.
3. ``yellow_filter_raw``: uncorrected yellow-filter cohort scored against the
   pill-neutralized HSV reference masks (tests color-cast generalization).
4. ``phone``: 2048x921 phone captures (row-aware panel crop).
5. ``dual_row``: wrapped dual-row 1080p captures (row-aware fixed crop).

Run::

    .venv/bin/python -m experiments.experiment_scripts.finetune_segmentation
"""

import argparse
import json
import random
import time
from pathlib import Path

import cv2
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import DataLoader, Dataset
import torchvision

import cube_counter as cc
from experiments.experiment_scripts import run_segmentation_matrix as rsm
from experiments.experiment_scripts import segmentation_gems as sg

DEFAULT_MODELS = ("deeplabv3_mobilenet_v3_large", "fcn_resnet50")
TRAIN_SIZE = (160, 192)  # (H, W), multiples of 32 close to native 162x199
IMAGENET_MEAN = np.array([0.485, 0.456, 0.406], dtype=np.float32)
IMAGENET_STD = np.array([0.229, 0.224, 0.225], dtype=np.float32)


def seed_everything(seed=42):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def select_device(requested="auto"):
    if requested == "auto":
        return "cuda" if torch.cuda.is_available() else "cpu"
    return requested


def build_binary_model(name, device):
    factory = getattr(torchvision.models.segmentation, name)
    model = factory(weights="DEFAULT")
    in_channels = model.classifier[4].in_channels
    model.classifier[4] = nn.Conv2d(in_channels, 1, kernel_size=1)
    model.aux_classifier = None
    return model.to(device)


def normalize_tile_bgr(tile_bgr):
    rgb = cv2.cvtColor(tile_bgr, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
    rgb = (rgb - IMAGENET_MEAN) / IMAGENET_STD
    return np.transpose(rgb, (2, 0, 1)).astype(np.float32)


def augment_tile_and_mask(tile_bgr, mask_u8):
    """Apply geometric and color-cast augmentations to a (tile, mask) pair."""
    img = tile_bgr.copy()
    mask = mask_u8.copy()

    if random.random() < 0.5:
        img = cv2.flip(img, 1)
        mask = cv2.flip(mask, 1)

    # Random small scale + translation to improve cross-resolution robustness.
    if random.random() < 0.7:
        h, w = img.shape[:2]
        scale = random.uniform(0.85, 1.15)
        tx = random.uniform(-0.06, 0.06) * w
        ty = random.uniform(-0.06, 0.06) * h
        mat = np.array(
            [[scale, 0.0, tx + (1 - scale) * w / 2.0],
             [0.0, scale, ty + (1 - scale) * h / 2.0]],
            dtype=np.float32,
        )
        img = cv2.warpAffine(
            img, mat, (w, h), flags=cv2.INTER_LINEAR,
            borderMode=cv2.BORDER_REPLICATE,
        )
        mask = cv2.warpAffine(
            mask, mat, (w, h), flags=cv2.INTER_NEAREST,
            borderMode=cv2.BORDER_CONSTANT, borderValue=0,
        )

    # Color jitter + per-channel gain shift (simulates display color casts).
    if random.random() < 0.8:
        img_f = img.astype(np.float32)
        gains = np.array(
            [random.uniform(0.75, 1.25) for _ in range(3)], dtype=np.float32
        )
        bias = random.uniform(-18.0, 18.0)
        img_f = np.clip(img_f * gains + bias, 0, 255)
        img = img_f.astype(np.uint8)

    if random.random() < 0.5:
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[:, :, 0] = (hsv[:, :, 0] + random.uniform(-15.0, 15.0)) % 180.0
        hsv[:, :, 1] = np.clip(hsv[:, :, 1] * random.uniform(0.75, 1.25), 0, 255)
        hsv[:, :, 2] = np.clip(hsv[:, :, 2] * random.uniform(0.8, 1.2), 0, 255)
        img = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)

    return img, mask


class SlotMaskDataset(Dataset):
    def __init__(self, samples, train=True, size=TRAIN_SIZE):
        self.samples = samples
        self.train = train
        self.size = size  # (H, W)

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        tile_bgr, mask_u8 = self.samples[idx][:2]
        if self.train:
            tile_bgr, mask_u8 = augment_tile_and_mask(tile_bgr, mask_u8)

        h, w = self.size
        tile_resized = cv2.resize(tile_bgr, (w, h), interpolation=cv2.INTER_LINEAR)
        mask_resized = cv2.resize(mask_u8, (w, h), interpolation=cv2.INTER_NEAREST)

        x = torch.from_numpy(normalize_tile_bgr(tile_resized))
        y = torch.from_numpy((mask_resized > 0).astype(np.float32)).unsqueeze(0)
        return x, y


def bce_dice_loss(logits, targets, eps=1e-6):
    bce = F.binary_cross_entropy_with_logits(logits, targets)
    probs = torch.sigmoid(logits)
    inter = (probs * targets).sum(dim=(1, 2, 3))
    denom = probs.sum(dim=(1, 2, 3)) + targets.sum(dim=(1, 2, 3))
    dice = 1.0 - ((2.0 * inter + eps) / (denom + eps)).mean()
    return bce + dice


def extract_hsv_training_samples(prepared_images):
    """Extract (tile_bgr, hsv_mask, meta) tuples from prepared six-column strips."""
    samples = []
    for item in prepared_images:
        img = item["pixels"]
        occupied = cc.find_occupied_slots(img)
        if not occupied:
            continue
        gem_zone = img[:int(img.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)]
        for slot_index in occupied:
            colour, hsv_mask = rsm.hsv_gem_mask_for_slot(gem_zone, slot_index)
            if hsv_mask is None or cv2.countNonZero(hsv_mask) == 0:
                continue
            size, solidity = cc.classify_size(hsv_mask)
            tile = sg.slot_gem_tile(img, slot_index)
            meta = {
                "image": item["image"],
                "slot": slot_index,
                "colour": colour,
                "hsv_size": size,
                "hsv_solidity": solidity,
            }
            samples.append((tile, hsv_mask, meta))
    return samples


def export_hsv_pseudo_masks(samples, out_dir):
    """Save (tile, binary HSV mask, overlay) PNGs, manifest, and contact sheet."""
    out = Path(out_dir)
    tiles_dir = out / "tiles"
    masks_dir = out / "masks"
    overlays_dir = out / "overlays"
    for d in (tiles_dir, masks_dir, overlays_dir):
        d.mkdir(parents=True, exist_ok=True)

    manifest = []
    preview_panels = []
    for idx, (tile, mask, meta) in enumerate(samples):
        stem = Path(meta["image"]).stem.replace(" ", "_")
        name = f"{idx:03d}_{stem}_slot{meta['slot']}_{meta['colour']}_{meta['hsv_size']}.png"
        tile_path = tiles_dir / name
        mask_path = masks_dir / name
        overlay_path = overlays_dir / name

        cv2.imwrite(str(tile_path), tile)
        cv2.imwrite(str(mask_path), mask)

        # Green-tinted mask overlay on the tile.
        overlay = tile.copy()
        tint = np.zeros_like(tile)
        tint[:, :, 1] = 255
        fg = mask > 0
        overlay[fg] = cv2.addWeighted(tile[fg], 0.55, tint[fg], 0.45, 0)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cv2.drawContours(overlay, contours, -1, (0, 255, 0), 2)
        cv2.imwrite(str(overlay_path), overlay)

        manifest.append({
            **meta,
            "tile": str(tile_path),
            "mask": str(mask_path),
            "overlay": str(overlay_path),
        })

        # Build up to 12 evenly spaced preview triples for a contact sheet.
        if len(preview_panels) < 12 and idx % max(1, len(samples) // 12) == 0:
            h, w = 120, 148
            t_r = cv2.resize(tile, (w, h))
            m_r = cv2.cvtColor(cv2.resize(mask, (w, h), interpolation=cv2.INTER_NEAREST), cv2.COLOR_GRAY2BGR)
            o_r = cv2.resize(overlay, (w, h))
            strip = np.hstack([t_r, m_r, o_r])
            label = f"{meta['colour']} {meta['hsv_size']} (sol={meta['hsv_solidity']:.2f})"
            header = np.full((22, strip.shape[1], 3), 20, dtype=np.uint8)
            cv2.putText(header, label, (6, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1, cv2.LINE_AA)
            preview_panels.append(np.vstack([header, strip]))

    if preview_panels:
        cols = 2
        rows = (len(preview_panels) + cols - 1) // cols
        cell_h, cell_w = preview_panels[0].shape[:2]
        pad = 6
        sheet = np.full((rows * cell_h + (rows + 1) * pad, cols * cell_w + (cols + 1) * pad, 3), 30, dtype=np.uint8)
        for i, panel in enumerate(preview_panels):
            r, c = divmod(i, cols)
            y0 = pad + r * (cell_h + pad)
            x0 = pad + c * (cell_w + pad)
            sheet[y0:y0 + cell_h, x0:x0 + cell_w] = panel
        cv2.imwrite(str(out / "contact_sheet.png"), sheet)

    (out / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
    return out


def train_model(model_name, train_samples, device, epochs, lr, batch_size=16):
    model = build_binary_model(model_name, device)
    dataset = SlotMaskDataset(train_samples, train=True, size=TRAIN_SIZE)
    loader = DataLoader(
        dataset, batch_size=batch_size, shuffle=True, drop_last=True
    )
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(
        optimizer, T_max=epochs
    )

    t0 = time.perf_counter()
    final_loss = 0.0
    model.train()
    for epoch in range(1, epochs + 1):
        losses = []
        for x, y in loader:
            x, y = x.to(device), y.to(device)
            optimizer.zero_grad()
            logits = model(x)["out"]
            loss = bce_dice_loss(logits, y)
            loss.backward()
            optimizer.step()
            losses.append(float(loss.item()))
        scheduler.step()
        final_loss = float(np.mean(losses))
        if epoch == 1 or epoch % 5 == 0 or epoch == epochs:
            elapsed = time.perf_counter() - t0
            print(
                f"  [{model_name}] epoch {epoch:02d}/{epochs} "
                f"loss={final_loss:.4f} ({elapsed:.1f}s)"
            )
    train_seconds = round(time.perf_counter() - t0, 2)
    model.eval()
    return model, {"epochs": epochs, "lr": lr, "final_loss": round(final_loss, 4),
                   "train_seconds": train_seconds, "train_tiles": len(train_samples)}


@torch.no_grad()
def predict_binary_mask(model, tile_bgr, device, threshold=0.5):
    height, width = tile_bgr.shape[:2]
    h_in, w_in = TRAIN_SIZE
    tile_resized = cv2.resize(tile_bgr, (w_in, h_in), interpolation=cv2.INTER_LINEAR)
    tensor = torch.from_numpy(normalize_tile_bgr(tile_resized)).unsqueeze(0).to(device)

    t0 = time.perf_counter()
    logits = model(tensor)["out"][0, 0]
    seconds = time.perf_counter() - t0

    probs = torch.sigmoid(logits).cpu().numpy()
    mask = ((probs >= threshold).astype(np.uint8)) * 255
    mask = cv2.resize(mask, (width, height), interpolation=cv2.INTER_NEAREST)
    return mask, seconds


def compute_iou(pred_mask, ref_mask):
    pred = pred_mask > 0
    ref = ref_mask > 0
    inter = int(np.logical_and(pred, ref).sum())
    union = int(np.logical_or(pred, ref).sum())
    return (inter / union) if union > 0 else 0.0


def evaluate_finetuned_on_cohort(model, input_images, ref_images, device, threshold=0.5):
    """Evaluate a fine-tuned model on ``input_images`` against HSV masks from ``ref_images``.

    Passing separate ``input_images`` and ``ref_images`` lets us feed raw
    yellow-filter tiles to the learned model while still scoring against the
    pill-neutralized HSV reference mask for the same image/slot.
    """
    rows = []
    for inp_item, ref_item in zip(input_images, ref_images):
        inp_img = inp_item["pixels"]
        ref_img = ref_item["pixels"]

        occupied = cc.find_occupied_slots(ref_img)
        if not occupied:
            continue
        ref_gem_zone = ref_img[:int(ref_img.shape[0] * cc.GEM_ZONE_BOTTOM_FRAC)]
        for slot_index in occupied:
            colour, hsv_mask = rsm.hsv_gem_mask_for_slot(ref_gem_zone, slot_index)
            hsv_pixels = int(cv2.countNonZero(hsv_mask)) if hsv_mask is not None else 0
            if hsv_pixels == 0:
                continue

            hsv_size, hsv_solidity = cc.classify_size(hsv_mask)
            tile = sg.slot_gem_tile(inp_img, slot_index)
            raw_mask, seconds = predict_binary_mask(
                model, tile, device=device, threshold=threshold
            )
            mask = sg.largest_component(raw_mask)
            learned_pixels = int(cv2.countNonZero(mask))
            iou = compute_iou(mask, hsv_mask)

            row = {
                "image": inp_item["image"],
                "row": inp_item["row"],
                "slot": slot_index,
                "colour": colour,
                "hsv_pixels": hsv_pixels,
                "hsv_size": hsv_size,
                "hsv_solidity": hsv_solidity,
                "learned_pixels": learned_pixels,
                "iou": round(iou, 4),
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
    base = rsm.summarise(rows)
    if rows:
        base["mean_iou"] = round(float(np.mean([r["iou"] for r in rows])), 4)
    return base


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Fine-tune segmentation models on HSV pseudo-masks."
    )
    parser.add_argument("--models", nargs="*", default=list(DEFAULT_MODELS))
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--train-images", type=int, default=40)
    parser.add_argument("--device", default="auto")
    parser.add_argument(
        "--output",
        default="experiments/experiment_files/experiments/segmentation_finetuned_matrix.json",
    )
    parser.add_argument(
        "--checkpoint-dir",
        default="experiments/experiment_files/experiments/finetuned_segmentation",
    )
    parser.add_argument(
        "--pseudo-masks-dir",
        default="experiments/experiment_files/experiments/finetuned_segmentation/hsv_pseudo_masks",
    )
    parser.add_argument(
        "--export-pseudo-masks-only",
        action="store_true",
        help="Export the HSV pseudo-masks to disk and exit without retraining.",
    )
    args = parser.parse_args(argv)

    seed_everything(args.seed)
    device = select_device(args.device)
    print(f"Running on device: {device}")

    # 1. Split unfiltered 1080p cohort at the image level (no leakage).
    unfiltered_paths = sorted(
        Path(p) for p in cc.find_images("experiments/experiment_files/cropped_output")
    )
    rng = random.Random(args.seed)
    shuffled = list(unfiltered_paths)
    rng.shuffle(shuffled)
    train_paths = sorted(shuffled[:args.train_images])
    test_paths = sorted(shuffled[args.train_images:])

    train_prepared, _ = rsm.prepare_images(train_paths, crop_mode="none")
    test_prepared, _ = rsm.prepare_images(test_paths, crop_mode="none")
    train_samples = extract_hsv_training_samples(train_prepared)
    print(
        f"Unfiltered split: {len(train_paths)} train images ({len(train_samples)} tiles), "
        f"{len(test_paths)} held-out test images"
    )
    if args.pseudo_masks_dir:
        exported = export_hsv_pseudo_masks(train_samples, args.pseudo_masks_dir)
        print(f"Exported {len(train_samples)} HSV pseudo-masks to {exported}")
        if args.export_pseudo_masks_only:
            return

    # 2. Prepare evaluation cohorts.
    yellow_paths = sorted(
        Path(p) for p in cc.find_images(
            "experiments/experiment_files/color_experiment_inputs/yellow_filter"
        )
    )
    yellow_pn, _ = rsm.prepare_images(
        yellow_paths, crop_mode="fixed", color_normalization="pill-neutral"
    )
    yellow_raw, _ = rsm.prepare_images(
        yellow_paths, crop_mode="fixed", color_normalization="none"
    )
    phone_paths = sorted(
        Path(p) for p in cc.find_images(
            "experiments/experiment_files/different_resolution/2048x921"
        )
    )
    phone_prep, _ = rsm.prepare_images(
        phone_paths, crop_mode="panel", row_aware=True
    )
    dual_paths = sorted(
        Path(p) for p in cc.find_images("experiments/experiment_files/dual_row")
    )
    dual_prep, _ = rsm.prepare_images(
        dual_paths, crop_mode="fixed", row_aware=True
    )

    cohorts = {
        "unfiltered_test": (test_prepared, test_prepared),
        "yellow_filter_pill_neutral": (yellow_pn, yellow_pn),
        "yellow_filter_raw": (yellow_raw, yellow_pn),
        "phone": (phone_prep, phone_prep),
        "dual_row": (dual_prep, dual_prep),
    }

    ckpt_dir = Path(args.checkpoint_dir)
    ckpt_dir.mkdir(parents=True, exist_ok=True)

    # Per-model training hyperparameters.
    model_hparams = {
        "deeplabv3_mobilenet_v3_large": {"epochs": 20, "lr": 3e-4},
        "fcn_resnet50": {"epochs": 15, "lr": 1e-4},
    }

    report = {
        "device": device,
        "seed": args.seed,
        "train_size_hw": list(TRAIN_SIZE),
        "split": {
            "train_images": [p.name for p in train_paths],
            "test_images": [p.name for p in test_paths],
            "train_tiles": len(train_samples),
        },
        "models": {},
    }

    for model_name in args.models:
        hp = model_hparams.get(model_name, {"epochs": 15, "lr": 2e-4})
        print(f"\n=== Training {model_name} (epochs={hp['epochs']}, lr={hp['lr']}) ===")
        model, train_meta = train_model(
            model_name, train_samples, device=device,
            epochs=hp["epochs"], lr=hp["lr"],
        )
        ckpt_path = ckpt_dir / f"{model_name}.pt"
        torch.save(model.state_dict(), ckpt_path)

        cohort_results = {}
        for cohort_name, (inp_imgs, ref_imgs) in cohorts.items():
            rows = evaluate_finetuned_on_cohort(
                model, inp_imgs, ref_imgs, device=device
            )
            summary = summarise(rows)
            cohort_results[cohort_name] = {"summary": summary, "rows": rows}
            print(
                f"  {cohort_name:28s}: masks={summary['slots_with_a_mask']}/{summary['slots']} "
                f"({summary['slots_with_a_mask_pct']}%), "
                f"size_agree={summary['size_agreement']}/{summary['slots']} "
                f"({summary['size_agreement_pct']}%), "
                f"mIoU={summary['mean_iou']:.3f}, "
                f"{summary['mean_seconds']}s/slot"
            )

        report["models"][model_name] = {
            "training": train_meta,
            "checkpoint": str(ckpt_path),
            "cohorts": cohort_results,
        }

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=1) + "\n")
    print(f"\nWrote {out_path}")


if __name__ == "__main__":
    main()
