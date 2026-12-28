"""Command line: python -m rice_analyzer.cli photo.jpg [--save out.jpg]"""

import argparse
import sys

import cv2

from rice_analyzer.measure import MeasurementError, measure_file


def main():
    parser = argparse.ArgumentParser(description="Measure rice grains in a photo.")
    parser.add_argument("photo")
    parser.add_argument("--save", metavar="FILE", help="save the labelled image")
    args = parser.parse_args()

    try:
        result = measure_file(args.photo)
    except MeasurementError as error:
        sys.exit(f"Error: {error}")

    lengths = result.lengths_mm
    print(f"Grains found : {len(lengths)}")
    print(f"Mean length  : {sum(lengths) / len(lengths):.1f} mm")
    print(f"Range        : {min(lengths):.1f} to {max(lengths):.1f} mm")
    for name, count in result.categories.items():
        print(f"{name:<13}: {count} ({100 * count / len(lengths):.1f}%)")

    if args.save and not cv2.imwrite(args.save, result.grain_image):
        sys.exit(f"Error: could not write {args.save}")


if __name__ == "__main__":
    main()
