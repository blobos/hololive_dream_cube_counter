"""The committed sample subset must reproduce exactly.

Every other end-to-end test depends on screenshots the author keeps outside the
repository, so a fresh clone can run the unit tests but cannot reproduce a single
experiment result. ``experiments/experiment_files/samples/`` fixes that: it is a
small committed subset with its own ground truth, and this test is what keeps it
honest. If a change to the detector regresses these eight dialogs, it fails here
before it can reach the paper.
"""

import json
from pathlib import Path

import pytest

import cube_counter as cc


SAMPLES = Path(__file__).resolve().parents[1] / "experiments" / "experiment_files" / "samples"


@pytest.fixture(scope="module")
def samples():
    if not SAMPLES.exists():
        pytest.skip(f"sample images not found at {SAMPLES}")
    truth = json.loads((SAMPLES / "ground_truth.json").read_text())
    return truth["per_image"]


def test_the_sample_subset_is_committed():
    """Guards the reproducibility claim: these files are not gitignored."""
    assert (SAMPLES / "ground_truth.json").exists()
    assert (SAMPLES / "manifest.json").exists()

    images = sorted(SAMPLES.glob("*.png"))
    assert len(images) >= 8, "the sample subset should cover a spread of dialogs"


def test_every_sample_has_ground_truth(samples):
    for name in samples:
        assert (SAMPLES / name).exists(), f"{name} is listed but missing"


def test_the_subset_covers_the_hard_cases(samples):
    """The subset is only useful if it exercises the cases the paper claims."""
    inventories = list(samples.values())

    assert any(len(inv) >= 5 for inv in inventories), "needs a many-label dialog"
    assert any(len(inv) == 1 for inv in inventories), "needs a single-label dialog"
    labels = {label for inv in inventories for label in inv}
    assert len(labels) >= 6, f"needs a spread of gem labels, found {len(labels)}"


def test_samples_reproduce_exactly(samples):
    """Runs the real production pipeline over the committed subset."""
    for name, expected in samples.items():
        slots, inventory = cc.count_gems(
            str(SAMPLES / name),
            crop_box=None,          # samples are already cropped to CROP_BOX
        )
        assert inventory == expected, f"{name}: got {inventory}, expected {expected}"