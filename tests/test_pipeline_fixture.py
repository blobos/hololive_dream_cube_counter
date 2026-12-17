"""Regression test against the hand-labelled ground truth.

The key is written by `python label_gems.py --export tests/fixtures/holocube_ground_truth.json`
after the screenshots have been labelled by hand. The screenshots themselves are
not redistributed, so this test falls back to the committed `samples/` subset when
the full set is unavailable -- otherwise it would silently skip on every fresh
clone and stop being a regression test at all.
"""

import json
import os
from pathlib import Path

import pytest

import cube_counter as cc

GROUND_TRUTH = Path(__file__).parent / "fixtures" / "holocube_ground_truth.json"
SAMPLES = Path(__file__).resolve().parents[1] / "experiments" / "experiment_files" / "samples"
IMAGES = Path(os.environ.get("HOLOCUBE_DIR", str(Path.home() / "Downloads" / "holocube")))

pytestmark = pytest.mark.skipif(
    not GROUND_TRUTH.exists(),
    reason="no ground truth yet: run label_gems.py --export tests/fixtures/holocube_ground_truth.json",
)


@pytest.fixture(scope="module")
def ground_truth():
    return json.loads(GROUND_TRUTH.read_text())



def test_ground_truth_is_self_consistent(ground_truth):
    per_image = ground_truth["per_image"]
    assert ground_truth["source_images"] == len(per_image)

    summed = {}
    for values in per_image.values():
        for label, qty in values.items():
            summed[label] = summed.get(label, 0) + qty
    assert ground_truth["totals"] == summed


def test_pipeline_matches_the_ground_truth(ground_truth):
    pytest.importorskip("rapidocr")

    # Fall back to the committed sample subset when the full capture set is not
    # present, so this stays a real regression test on a fresh clone.
    if all((IMAGES / name).exists() for name in ground_truth["per_image"]):
        images_dir, crop = IMAGES, cc.auto_crop_box
        expected = ground_truth["per_image"]
    elif (SAMPLES / "ground_truth.json").exists():
        images_dir = SAMPLES
        crop = lambda _path: None                 # samples are already cropped
        expected = json.loads((SAMPLES / "ground_truth.json").read_text())["per_image"]
    else:
        pytest.skip(f"no labelled screenshots in {IMAGES} and no samples fixture")

    problems = []
    for name, ground_truth_inventory in expected.items():
        path = str(images_dir / name)
        _slots, prediction = cc.count_gems(path, crop_box=crop(path))
        for label in cc.LABEL_ORDER:
            predicted_value = prediction.get(label, 0)
            truth_value = ground_truth_inventory.get(label, 0)
            if predicted_value != truth_value:
                problems.append(
                    f"{name}  {label:<14} prediction {predicted_value:>9,}   "
                    f"ground truth {truth_value:>9,}"
                )

    assert not problems, (f"{len(problems)} value(s) differ from ground truth:\n"
                          + "\n".join(problems))
