"""Regression test against the hand-labelled ground truth.

The key is written by `python label_gems.py --export tests/fixtures/holocube_ground_truth.json`
after the screenshots have been labelled by hand. Point HOLOCUBE_DIR at the
folder holding those screenshots (default ~/Downloads/holocube).
"""

import json
import os
from pathlib import Path

import pytest

import cube_counter as cc

GROUND_TRUTH = Path(__file__).parent / "fixtures" / "holocube_ground_truth.json"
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
    pytest.importorskip("easyocr")

    missing = [name for name in ground_truth["per_image"] if not (IMAGES / name).exists()]
    if missing:
        pytest.skip(f"{len(missing)} labelled screenshots missing from {IMAGES}")

    problems = []
    for name, ground_truth_inventory in ground_truth["per_image"].items():
        path = str(IMAGES / name)
        _slots, prediction = cc.count_gems(path, crop_box=cc.auto_crop_box(path))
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
