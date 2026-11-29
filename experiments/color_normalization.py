"""Experimental white balance based on the quantity-pill band."""

import cv2
import numpy as np

import cube_counter as cc


FILTER_OFF_REFERENCE_BGR = np.array([238.0, 233.0, 233.0])
PILL_BRIGHTNESS_THRESHOLD = 190
MIN_REFERENCE_PIXELS = 100


def _pill_reference_samples(img_bgr):
    if img_bgr.ndim != 3 or img_bgr.shape[2] != 3:
        raise ValueError("Expected a three-channel BGR strip")

    height = img_bgr.shape[0]
    y0, y1 = (int(height * fraction) for fraction in cc.PILL_ZONE_FRAC)
    if y1 <= y0:
        raise ValueError("Quantity-pill reference band is empty")

    band = img_bgr[y0:y1]
    value = cv2.cvtColor(band, cv2.COLOR_BGR2HSV)[..., 2]
    samples = band[value > PILL_BRIGHTNESS_THRESHOLD]
    if len(samples) < MIN_REFERENCE_PIXELS:
        raise ValueError(
            "Could not find a reliable quantity-pill reference in the cropped strip"
        )
    return samples


def estimate_pill_reference(img_bgr):
    """Return the median bright-pill BGR sample from a cropped strip."""
    samples = _pill_reference_samples(img_bgr)
    return tuple(float(channel) for channel in np.median(samples, axis=0))


def apply_color_gains(img_bgr, gains):
    """Apply per-channel BGR gains, clipping to the image's 8-bit range."""
    gain_array = np.asarray(gains, dtype=np.float32)
    if gain_array.shape != (3,) or np.any(gain_array <= 0):
        raise ValueError("Color gains must contain three positive channel values")
    if img_bgr.ndim != 3 or img_bgr.shape[2] != 3:
        raise ValueError("Expected a three-channel BGR image")

    return np.clip(img_bgr.astype(np.float32) * gain_array, 0, 255).astype(np.uint8)


def normalize_from_pill_band(img_bgr):
    """White-balance a strip and report the sampled reference and clipping."""
    samples = _pill_reference_samples(img_bgr)
    reference = np.median(samples, axis=0).astype(np.float32)
    if np.any(reference <= 0):
        raise ValueError("Quantity-pill reference has a zero color channel")

    gains = FILTER_OFF_REFERENCE_BGR.astype(np.float32) / reference
    scaled = img_bgr.astype(np.float32) * gains
    corrected = np.clip(scaled, 0, 255).astype(np.uint8)
    clipped_pixels_pct = 100 * np.any(scaled > 255, axis=2).mean()
    return corrected, {
        "reference_bgr": [float(value) for value in reference],
        "gains": [float(value) for value in gains],
        "reference_pixels": int(len(samples)),
        "clipped_pixel_pct": round(float(clipped_pixels_pct), 3),
    }
