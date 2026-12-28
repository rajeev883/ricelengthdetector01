"""Rice grain measurement with OpenCV. No GUI code lives here.

Expected photo: a dark 10 mm reference strip in the left half and the rice
grains in the right half, on a plain light background.
"""

import math
from dataclasses import dataclass

import cv2
import numpy as np

STRIP_LENGTH_MM = 10

# Tuned for the photos in samples/ (about 3000 x 4000 px).
GRAIN_THRESHOLD = 185
MIN_GRAIN_AREA = 2000
MAX_GRAIN_AREA = 25000


class MeasurementError(ValueError):
    """The photo could not be measured."""


@dataclass
class Result:
    strip_length_px: float
    lengths_mm: list
    categories: dict
    strip_image: np.ndarray  # left half, strip outlined
    grain_image: np.ndarray  # right half, grains outlined and labelled


def find_strip(image):
    """Return the rotated rectangle around the largest dark object."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    _, mask = cv2.threshold(
        blurred, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )
    mask = cv2.morphologyEx(
        mask, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8), iterations=2
    )
    edges = cv2.Canny(mask, 50, 150)
    contours, _ = cv2.findContours(
        edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )
    if not contours:
        raise MeasurementError("No reference strip found in the left half.")
    rect = cv2.minAreaRect(max(contours, key=cv2.contourArea))
    if max(rect[1]) == 0:
        raise MeasurementError("No reference strip found in the left half.")
    return rect


def find_grains(image):
    """Return a rotated rectangle for each grain-sized bright object."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, GRAIN_THRESHOLD, 255, cv2.THRESH_BINARY)
    edges = cv2.Canny(binary, 120, 300)
    edges = cv2.dilate(edges, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)))
    contours, _ = cv2.findContours(
        edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )
    return [
        cv2.minAreaRect(c)
        for c in contours
        if MIN_GRAIN_AREA < cv2.contourArea(c) < MAX_GRAIN_AREA
    ]


def categorise(lengths):
    """Count grains by length relative to the longest grain in the photo.

    Long: over 60 % of the longest. Medium: 30 to 60 %. Short: under 30 %.
    """
    counts = {"Short": 0, "Medium": 0, "Long": 0}
    longest = max(lengths, default=0)
    for length in lengths:
        if length > 0.6 * longest:
            counts["Long"] += 1
        elif length >= 0.3 * longest:
            counts["Medium"] += 1
        else:
            counts["Short"] += 1
    return counts


def measure(image):
    """Measure every grain in a BGR photo and return a Result."""
    middle = image.shape[1] // 2
    strip_image = image[:, :middle].copy()
    grain_image = image[:, middle:].copy()

    strip = find_strip(strip_image)
    strip_length_px = max(strip[1])
    cv2.drawContours(strip_image, [_corners(strip)], 0, (0, 255, 0), 2)

    grains = find_grains(grain_image)
    if not grains:
        raise MeasurementError("No rice grains found in the right half.")

    lengths = []
    for rect in grains:
        length_mm = math.trunc(max(rect[1])) * STRIP_LENGTH_MM / strip_length_px
        lengths.append(length_mm)
        box = _corners(rect)
        cv2.drawContours(grain_image, [box], 0, (0, 0, 255), 2)
        cv2.putText(
            grain_image,
            f"{length_mm:.1f}",
            (int(box[0][0]), int(box[0][1]) - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            (255, 0, 0),
            2,
            cv2.LINE_AA,
        )

    return Result(
        strip_length_px, lengths, categorise(lengths), strip_image, grain_image
    )


def measure_file(path):
    image = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if image is None:
        raise MeasurementError(f"Could not read an image from {path}")
    return measure(image)


def _corners(rect):
    return np.intp(cv2.boxPoints(rect))
