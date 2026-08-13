# client_passenger/gui/map_window.py

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl
from PyQt5.QtGui import QFont
import urllib.parse

import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")
class MapWindow(QWidget):
    """Simple map window that shows the route"""
    
    def __init__(self, origin: str, destination: str, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Route Map - AUBus")
        self.setMinimumSize(900, 700)

        layout = QVBoxLayout(self)
        
        # Apply styling
        self.setStyleSheet("""
            QWidget {
                background-color: #fde9df;
            }
            QPushButton {
                background-color: #f08ca5;
                color: white;
                border-radius: 10px;
                padding: 8px 15px;
                font-size: 11pt;
            }
            QPushButton:hover {
                background-color: #ff9eb6;
            }
        """)

        # Top bar with route info and close button
        top_bar = QHBoxLayout()
        
        route_label = QLabel(f"📍 Route: {origin} → {destination}")
        route_label.setFont(QFont("Courier", 12, QFont.Bold))
        route_label.setStyleSheet("color: #4b0537; padding: 10px;")
        top_bar.addWidget(route_label)
        
        top_bar.addStretch()
        
        close_btn = QPushButton("✕ Close")
        close_btn.clicked.connect(self.close)
        top_bar.addWidget(close_btn)
        
        layout.addLayout(top_bar)

        # Map display
        self.browser = QWebEngineView()
        
        # Build Google Maps embed URL with English language
        origin_encoded = urllib.parse.quote(origin)
        dest_encoded = urllib.parse.quote(destination)
        
        # Create clean HTML with embedded map
        map_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <style>
                body, html {{
                    margin: 0;
                    padding: 0;
                    height: 100%;
                    overflow: hidden;
                }}
                iframe {{
                    width: 100%;
                    height: 100%;
                    border: none;
                }}
            </style>
        </head>
        <body>
            <iframe
                src="https://www.google.com/maps/embed/v1/directions?key={GOOGLE_MAPS_API_KEY}&origin={origin_encoded}&destination={dest_encoded}&language=en"
                allowfullscreen>
            </iframe>
        </body>
        </html>
        """
        
        self.browser.setHtml(map_html)
        layout.addWidget(self.browser)