from PyQt5.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout
from PyQt5.QtGui import QPixmap
import json

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kids Learning App")

        self.label = QLabel("Click button to load images")
        self.button = QPushButton("Show Animals")

        self.button.clicked.connect(self.load_images)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.button)

        self.setLayout(layout)

    def load_images(self):
        with open("images.json") as f:
            data = json.load(f)

        # Load first animal image
        url = data["computer"][0]
    

        pixmap = QPixmap()
        self.label.setPixmap(pixmap)