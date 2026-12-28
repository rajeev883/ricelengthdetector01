# Rice Grain Length Detector

Measures the length of every rice grain in a photo, in millimetres, using OpenCV. A 10 mm reference strip in the same photo sets the scale, so no fixed camera distance is needed.

![Rice grains outlined in red, each labelled with its length in millimetres](docs/images/result.jpg)

**Built with:** Python, OpenCV, NumPy, PyQt5, Matplotlib. The project website uses React, Vite and Tailwind CSS.

## Demo

[![Screen recording of the app opening two photos and measuring the grains](docs/images/demo.gif)](website/assets/video_1.mp4)

*Shown at double speed, recorded on an earlier version of the app window. [Full recording (28 s)](website/assets/video_1.mp4).*

## Why

Rice is graded partly by grain length, and measuring grains one by one by hand is slow. This project does it from a single photo: it finds the grains, measures each one and reports how many are short, medium and long.

## The app

![Desktop app showing the original photo, the detected strip, the measured grains and the list of lengths](docs/images/app.png)

## Run it

Tested with Python 3.13.

```bash
git clone https://github.com/rajeev883/ricelengthdetector01.git
cd ricelengthdetector01
pip install -r requirements.txt
```

Open the desktop app, click **Choose File** and pick a photo from `samples/`:

```bash
python -m rice_analyzer.app
```

Or measure a photo from the command line:

```bash
python -m rice_analyzer.cli samples/sample_2.jpg --save result.jpg
```

```text
Grains found : 16
Mean length  : 7.8 mm
Range        : 6.5 to 8.6 mm
Short        : 0 (0.0%)
Medium       : 0 (0.0%)
Long         : 16 (100.0%)
```

## How it works

1. **Split the photo.** The reference strip is in the left half and the grains are in the right half.
2. **Find the scale.** Otsu thresholding isolates the dark strip. Its length in pixels equals 10 mm.
3. **Find the grains.** A brightness threshold, Canny edge detection and contours pick out each grain. An area filter removes specks and large shapes.
4. **Measure.** A rotated rectangle is fitted to each grain, so the angle it lies at does not matter. Its longer side is converted to millimetres.
5. **Group by length.** Each grain is compared with the longest grain in the photo: over 60% is long, 30% to 60% is medium, and under 30% is short.

The measuring code is in [`rice_analyzer/measure.py`](rice_analyzer/measure.py).

## Known limits

- **Accuracy has not been measured** against caliper readings in this repository.
- Grains must not touch or overlap, because touching grains are not separated.
- Grains left of the photo's centre line are missed, which happens in `sample_1.jpg` and `sample_3.jpg`.
- The brightness threshold is fixed, so uneven lighting can cause false detections. `sample_1.jpg` reports 41 grains, but two of those are patches of empty paper.
- The length groups are relative to each photo. They are not an official rice grading standard.

## Project layout

```text
rice_analyzer/   measuring code, desktop app and command line tool
samples/         three test photos
tests/           automated tests
website/         project website (React)
docs/images/     pictures used in this README
```

Run the tests with `python -m pytest`. To run the website locally, use `cd website && npm install && npm run dev`.

## Team

A two-member college mini project.

- **Rajeev Ranjan Yadav** ([@rajeev883](https://github.com/rajeev883)): OpenCV measuring code, testing and project report
- **Dheeraj** ([@Dheeraj101097](https://github.com/Dheeraj101097)): PyQt5 desktop app. The [original repository](https://github.com/Dheeraj101097/ricelengthdetector) is on their account.
