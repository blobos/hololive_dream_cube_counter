"""Archive handling: .zip via the standard library, .7z via py7zr.

The .7z tests build their own tiny archives, so they need no screenshots and no
7-Zip program installed. That is exactly the regression they guard: patool used
to be the only .7z path, and it fails ("patool can not unpack") on machines
without a 7z/7zz/unar binary.

Loose image files (a bare .png/.jpg passed as a source) are staged into
`<extract_dir>/_loose_images`, so expand_archives still returns folders and the
rest of the pipeline is unchanged. Those tests are here too.
"""

import os
import zipfile

import cv2
import numpy as np
import pytest

import cube_counter as cc


def write_png(path, value=120):
    """Writes a tiny image and returns its path, as a str for the cc helpers."""
    img = np.full((12, 16, 3), value, np.uint8)
    assert cv2.imwrite(str(path), img)
    return str(path)


def test_crop_images_keeps_an_already_cropped_strip_unchanged(tmp_path):
    source_dir = tmp_path / "input"
    source_dir.mkdir()
    image = np.full((225, 1194, 3), 120, np.uint8)
    source = source_dir / "strip.png"
    assert cv2.imwrite(str(source), image)

    cropped = cc.crop_images([str(source_dir)], output_dir=str(tmp_path / "output"))

    assert len(cropped) == 1
    assert np.array_equal(cv2.imread(cropped[0]), image)


def test_crop_images_skips_image_that_does_not_fit_crop_box(tmp_path, capsys):
    source_dir = tmp_path / "input"
    source_dir.mkdir()
    write_png(source_dir / "too-small.png")

    cropped = cc.crop_images([str(source_dir)], output_dir=str(tmp_path / "output"))

    assert cropped == []
    assert "crop requires at least" in capsys.readouterr().out


def test_extract_zip(tmp_path):
    src = write_png(tmp_path / "shot.png")
    archive = tmp_path / "shots.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.write(src, arcname=os.path.basename(src))

    dest = tmp_path / "out"
    cc.extract_archive(str(archive), str(dest))

    assert (dest / "shot.png").is_file()


def test_extract_7z_needs_no_external_binary(tmp_path):
    py7zr = pytest.importorskip("py7zr")

    src = write_png(tmp_path / "shot.png")
    archive = tmp_path / "shots.7z"
    with py7zr.SevenZipFile(str(archive), "w") as zf:
        zf.write(src, arcname=os.path.basename(src))

    dest = tmp_path / "out"
    cc.extract_archive(str(archive), str(dest))

    assert (dest / "shot.png").is_file()


def test_expand_archives_unpacks_nested_archives(tmp_path):
    py7zr = pytest.importorskip("py7zr")

    inner_image = write_png(tmp_path / "inner.png")
    inner_zip = tmp_path / "inner.zip"
    with zipfile.ZipFile(inner_zip, "w") as zf:
        zf.write(inner_image, arcname=os.path.basename(inner_image))

    outer_7z = tmp_path / "outer.7z"
    with py7zr.SevenZipFile(str(outer_7z), "w") as zf:
        zf.write(str(inner_zip), arcname=inner_zip.name)

    folders = cc.expand_archives([str(outer_7z)], extract_dir=str(tmp_path / "extract"))
    found = [p for folder in folders for p in cc.find_images(folder)]

    assert [os.path.basename(p) for p in found] == ["inner.png"]
# --- Loose image files as sources --------------------------------------------

def find_image_names(folders):
    """Every image expand_archives pointed at, as bare filenames."""
    return [os.path.basename(p) for folder in folders for p in cc.find_images(folder)]


def test_expand_archives_accepts_a_single_bare_image(tmp_path):
    source = write_png(tmp_path / "shot.png")

    folders = cc.expand_archives([source], extract_dir=str(tmp_path / "extract"))

    assert find_image_names(folders) == ["shot.png"]


def test_expand_archives_accepts_several_bare_images(tmp_path):
    sources = [write_png(tmp_path / f"shot{i}.png") for i in range(3)]

    folders = cc.expand_archives(sources, extract_dir=str(tmp_path / "extract"))

    assert sorted(find_image_names(folders)) == ["shot0.png", "shot1.png", "shot2.png"]


def test_expand_archives_accepts_images_mixed_with_an_archive(tmp_path):
    image = write_png(tmp_path / "loose.png")
    archived = write_png(tmp_path / "archived.png")
    archive = tmp_path / "shots.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.write(archived, arcname=os.path.basename(archived))

    folders = cc.expand_archives([image, str(archive)], extract_dir=str(tmp_path / "extract"))

    assert sorted(find_image_names(folders)) == ["archived.png", "loose.png"]


def test_expand_archives_keeps_loose_images_in_their_own_folder(tmp_path):
    image = write_png(tmp_path / "loose.png")

    folders = cc.expand_archives([image], extract_dir=str(tmp_path / "extract"))

    assert folders == [os.path.join(str(tmp_path / "extract"), cc.LOOSE_IMAGES_SUBDIR)]


def test_expand_archives_skips_a_non_image_non_archive_file(tmp_path, capsys):
    notes = tmp_path / "notes.txt"
    notes.write_text("not a screenshot")

    folders = cc.expand_archives([str(notes)], extract_dir=str(tmp_path / "extract"))

    assert folders == []
    assert f"Skipping {notes} (not a folder or a supported archive)" in capsys.readouterr().out


def test_expand_archives_does_not_count_a_path_passed_twice(tmp_path):
    image = write_png(tmp_path / "shot.png")

    folders = cc.expand_archives([image, image], extract_dir=str(tmp_path / "extract"))

    assert find_image_names(folders) == ["shot.png"]


def test_expand_archives_gives_same_named_images_distinct_staged_names(tmp_path):
    for name in ("a", "b"):
        (tmp_path / name).mkdir()
    first = write_png(tmp_path / "a" / "shot.png", value=10)
    second = write_png(tmp_path / "b" / "shot.png", value=20)

    folders = cc.expand_archives([first, second], extract_dir=str(tmp_path / "extract"))

    assert sorted(find_image_names(folders)) == ["shot.png", "shot_2.png"]


def test_run_pipeline_counts_a_single_bare_image(tmp_path, monkeypatch):
    """Full run_pipeline path with OCR stubbed out, so it stays fast and offline."""
    # Already-cropped strip, so crop_images keeps it as-is (no 1557x560 needed).
    image = tmp_path / "strip.png"
    assert cv2.imwrite(str(image), np.full((225, 1194, 3), 120, np.uint8))
    seen = {}

    monkeypatch.setattr(cc, "EXTRACT_DIR", str(tmp_path / "extract"))
    monkeypatch.setattr(cc, "CROPPED_DIR", str(tmp_path / "cropped"))

    def fake_cumulative_gem_count(paths, **kwargs):
        seen["paths"] = [os.path.basename(p) for p in paths]
        seen["kwargs"] = kwargs
        return {"blue big": 40}, {p: {"blue big": 40} for p in paths}

    monkeypatch.setattr(cc, "cumulative_gem_count", fake_cumulative_gem_count)

    totals, per_image = cc.run_pipeline([str(image)])

    assert totals == {"blue big": 40}
    assert len(per_image) == 1
    assert seen["paths"] == ["strip.png"]  # the staged copy, then cropped as-is
    assert seen["kwargs"]["row_aware"] is False
    assert (tmp_path / "extract" / cc.LOOSE_IMAGES_SUBDIR / "strip.png").is_file()
    assert (tmp_path / "cropped" / "strip.png").is_file()