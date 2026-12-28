from pathlib import Path

import cv2
import numpy as np
import pytest

from rice_analyzer.measure import MeasurementError, categorise, measure, measure_file

SAMPLES = Path(__file__).parent.parent / "samples"


def synthetic_photo(grain=True):
    """A 300 px strip (10 mm) and, optionally, one 180 px (6 mm) grain."""
    photo = np.full((1000, 1600, 3), 150, np.uint8)
    cv2.rectangle(photo, (200, 300), (259, 599), (20, 20, 20), -1)
    if grain:
        cv2.rectangle(photo, (1100, 400), (1149, 579), (230, 230, 230), -1)
    return photo


def test_known_length_is_recovered():
    result = measure(synthetic_photo())
    assert len(result.lengths_mm) == 1
    assert result.lengths_mm[0] == pytest.approx(6.0, abs=0.2)


# Grain counts the original version of the app gave for these photos.
@pytest.mark.parametrize(
    "name, count", [("sample_1.jpg", 41), ("sample_2.jpg", 16), ("sample_3.jpg", 30)]
)
def test_sample_photos_give_the_same_counts(name, count):
    assert len(measure_file(SAMPLES / name).lengths_mm) == count


def test_categories_are_relative_to_the_longest_grain():
    assert categorise([10, 7, 5, 2]) == {"Short": 1, "Medium": 1, "Long": 2}


def test_photo_without_grains_gives_a_clear_error():
    with pytest.raises(MeasurementError, match="No rice grains"):
        measure(synthetic_photo(grain=False))


def test_blank_photo_gives_a_clear_error():
    with pytest.raises(MeasurementError, match="No reference strip"):
        measure(np.full((1000, 1600, 3), 150, np.uint8))


def test_unreadable_file_gives_a_clear_error(tmp_path):
    with pytest.raises(MeasurementError, match="Could not read"):
        measure_file(tmp_path / "missing.jpg")
