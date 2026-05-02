import sys
import json
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PyQt5.QtGui import QPixmap


class ImageViewer(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Image Viewer")

        # Load JSON
        with open("images.json") as f:
            data = json.load(f)

        self.images = data["computer"]  
        self.index = 0

        # UI
        self.label = QLabel("Loading...")
        self.label.setFixedSize(300, 300)
        self.label.setScaledContents(True)

        self.next_btn = QPushButton("Next")
        self.prev_btn = QPushButton("Previous")

        self.next_btn.clicked.connect(self.next_image)
        self.prev_btn.clicked.connect(self.prev_image)

        layout = QVBoxLayout()
        btn_layout = QHBoxLayout()

        btn_layout.addWidget(self.prev_btn)
        btn_layout.addWidget(self.next_btn)

        layout.addWidget(self.label)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

        self.show_image()

    def show_image(self):
        url = self.images[self.index]

        try:
            response = requests.get(url)
            response.raise_for_status()

            pixmap = QPixmap()
            pixmap.loadFromData(response.content)

            if pixmap.isNull():
                self.label.setText("Failed to load image")
            else:
                self.label.setPixmap(pixmap)

        except Exception as e:
            self.label.setText(f"Error: {e}")

    def next_image(self):
        self.index = (self.index + 1) % len(self.images)
        self.show_image()

    def prev_image(self):
        self.index = (self.index - 1) % len(self.images)
        self.show_image()


app = QApplication(sys.argv)
window = ImageViewer()
window.show()
sys.exit(app.exec_())