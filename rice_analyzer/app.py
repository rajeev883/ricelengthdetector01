"""Desktop app: choose a photo and see the grain measurements."""

import sys
from pathlib import Path

import cv2
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PyQt5.QtWidgets import (
    QApplication,
    QFileDialog,
    QHBoxLayout,
    QMainWindow,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from rice_analyzer.measure import MeasurementError, measure

BACKGROUND = Path(__file__).parent / "assets" / "background.jpg"


class RiceGrainAnalyzer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Rice Grain Length Detection")
        self.resize(1600, 900)

        self.upload_button = QPushButton("Choose File")
        self.upload_button.clicked.connect(self.choose_file)
        self.results_text = QTextEdit()
        self.results_text.setReadOnly(True)
        self.figure = Figure(layout="constrained")
        self.canvas = FigureCanvas(self.figure)

        left_panel = QVBoxLayout()
        left_panel.addWidget(self.upload_button)
        left_panel.addWidget(self.results_text)

        layout = QHBoxLayout()
        layout.addLayout(left_panel, 2)
        layout.addWidget(self.canvas, 5)
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        background = cv2.imread(str(BACKGROUND))
        if background is not None:
            self.show_images([("", cv2.resize(background, (900, 600)))])

    def choose_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Open Image", "", "Image Files (*.jpg *.jpeg *.png)"
        )
        if path:
            self.analyse(path)

    def analyse(self, path):
        self.results_text.clear()
        self.figure.clear()
        self.canvas.draw()

        image = cv2.imread(path, cv2.IMREAD_COLOR)
        try:
            if image is None:
                raise MeasurementError("This file could not be read as an image.")
            result = measure(image)
        except MeasurementError as error:
            self.results_text.setPlainText(str(error))
            return

        total = len(result.lengths_mm)
        lines = [
            f"Reference strip: {result.strip_length_px:.2f} pixels = 10 mm",
            f"Number of rice grains: {total}",
            "",
        ]
        for name, count in result.categories.items():
            lines.append(f"{name}: {count} ({100 * count / total:.1f}%)")
        lines.append("")
        lines += [f"Grain length: {mm:.1f} mm" for mm in result.lengths_mm]
        self.results_text.setPlainText("\n".join(lines))

        self.show_images([
            ("Original", image),
            ("Reference strip", result.strip_image),
            ("Grains", result.grain_image),
        ])

    def show_images(self, images):
        self.figure.clear()
        for position, (title, image) in enumerate(images, start=1):
            axis = self.figure.add_subplot(1, len(images), position)
            axis.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
            axis.set_title(title)
            axis.axis("off")
        self.canvas.draw()


def main():
    app = QApplication(sys.argv)
    window = RiceGrainAnalyzer()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
