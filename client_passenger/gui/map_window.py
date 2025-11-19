# client_passenger/gui/map_window.py

from PyQt5.QtWidgets import QWidget, QVBoxLayout
#from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl


class MapWindow(QWidget):
    def __init__(self, origin: str, destination: str, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Route Map")
        self.setMinimumSize(800, 600)

        layout = QVBoxLayout(self)

        self.browser = QWebEngineView()

        # Build a Google Maps directions URL
        url = f"https://www.google.com/maps/dir/{origin.replace(' ', '+')}/{destination.replace(' ', '+')}"
        self.browser.setUrl(QUrl(url))

        layout.addWidget(self.browser)
