from PyQt5.QtWidgets import QFrame, QVBoxLayout, QLabel, QHBoxLayout
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, QUrl, QTimer
from PyQt5.QtNetwork import QNetworkAccessManager, QNetworkRequest
import json
import urllib.parse

# Common Lebanese places -> quick exact-match coords (override for neighborhoods)
LOCAL_COORDS = {
    "AUB": (33.9024, 35.4788),
    "Beirut": (33.8938, 35.5018),
    "Achrafye": (33.8869, 35.5179),
    "Saifi": (33.8973, 35.5122),
    "Jnah": (33.8626, 35.4875),
    "Cola": (33.8768, 35.5053),
    "Haret Hreik": (33.8487, 35.5092),
    "Jounieh": (33.9806, 35.6170),
    "Zouk Mikael": (33.9817, 35.6196),
    "Kaslik": (33.9809, 35.6353),
    "Jal El Dib": (33.9294, 35.5758),
    "Dbayeh": (33.9399, 35.5954),
    "Dora": (33.9087, 35.5517),
    "Doha": (33.9220, 35.6065),
    "Aley": (33.8087, 35.5973),
    "Baabda": (33.8341, 35.5444),
    "Hazmieh": (33.8524, 35.5428),
    "Choueifat": (33.8146, 35.5088),
    "Saida": (33.5631, 35.3689),
    "Batroun": (34.2550, 35.6581),
    "Jbeil": (34.1230, 35.6518),
    "Nabatieh": (33.3789, 35.4839),
    "Beqaa": (33.8500, 35.9000),  # broad region; adjust if needed
    "Sanayeh": (33.8886, 35.4899),
    "Verdun": (33.8859, 35.4856),
    "Salim Salam": (33.8794, 35.4952),
    "Mazraa": (33.8788, 35.5095),
}
def _icon_for_code(code: int) -> str:
    # Open-Meteo weathercode → emoji
    if code == 0:
        return "☀️"      # clear
    if code in (1, 2):
        return "🌤️"      # mainly clear / partly cloudy
    if code == 3:
        return "☁️"      # overcast
    if code in (45, 48):
        return "🌫"      # fog
    if code in (51, 53, 55, 56, 57):
        return "🌦"      # drizzle / freezing drizzle
    if code in (61, 63, 65, 80, 81, 82):
        return "🌧"      # rain / showers
    if code in (66, 67):
        return "🌧️"      # freezing rain
    if code in (71, 73, 75, 77, 85, 86):
        return "🌨️"      # snow
    if code in (95, 96, 99):
        return "⛈️"      # thunderstorm
    return "❓"           # unknown

class WeatherWidget(QFrame):
    def __init__(self, parent=None, location_name="Beirut", refresh_minutes=15):
        super().__init__(parent)
        self.setObjectName("WeatherWidget")
        self.setStyleSheet("""
            QFrame#WeatherWidget {
                background-color:#f3c3c5;
                border-radius:20px;
                padding:10px;
            }
            QLabel {
                color:#4b0537;
                background:transparent;
            }
        """)

        self.layout = QVBoxLayout(self)
        self.title = QLabel("Weather")
        self.title.setFont(QFont("Times New Roman", 20))
        self.title.setAlignment(Qt.AlignCenter)


        self.row = QHBoxLayout()
        self.row.setAlignment(Qt.AlignCenter)
        self.icon = QLabel("⌛")                    # placeholder icon
        self.icon.setFont(QFont("Times New Roman", 18))
        self.temp = QLabel("Loading…")
        self.temp.setFont(QFont("Times New Roman", 18))
        self.row.addWidget(self.icon, 0, Qt.AlignRight)
        self.row.addWidget(self.temp, 0, Qt.AlignLeft)

        self.desc = QLabel("")
        self.layout.addWidget(self.title, alignment=Qt.AlignHCenter)
        self.layout.addLayout(self.row)
        self.layout.addWidget(self.desc, alignment=Qt.AlignHCenter)

        self.location_name = location_name.strip()
        self.lat = None
        self.lon = None

        self.net = QNetworkAccessManager(self)
        self.net.finished.connect(self._on_reply)

        # First resolve (local or geocode), then fetch weather
        self._resolve_and_refresh()

        # Optional auto-refresh
        if refresh_minutes and refresh_minutes > 0:
            self.timer = QTimer(self)
            self.timer.timeout.connect(self.refresh_weather_only)
            self.timer.start(refresh_minutes * 60 * 1000)

    def _resolve_and_refresh(self):
        # 1) Try local exact match (case-insensitive)
        key = self.location_name.lower()
        found = next(((lat, lon) for name, (lat, lon) in LOCAL_COORDS.items()
                      if name.lower() == key), None)
        if found:
            self.lat, self.lon = found
            self.refresh_weather_only()
            return

        # 2) Otherwise use Open-Meteo geocoding (free, no key)
        q = urllib.parse.quote(self.location_name)
        url = QUrl(f"https://geocoding-api.open-meteo.com/v1/search?name={q}&count=1&language=en&format=json")
        reply = self.net.get(QNetworkRequest(url))
        reply.setProperty("kind", "geocode")

    def refresh_weather_only(self):
        if self.lat is None or self.lon is None:
            # If location still unresolved, try resolving again
            self._resolve_and_refresh()
            return
        url = QUrl(f"https://api.open-meteo.com/v1/forecast?latitude={self.lat}&longitude={self.lon}&current_weather=true")
        reply = self.net.get(QNetworkRequest(url))
        reply.setProperty("kind", "weather")

    def _on_reply(self, reply):
        kind = reply.property("kind")
        if reply.error():
            if kind == "geocode":
                self.temp.setText("N/A")
                self.desc.setText("Location not found")
            else:
                self.temp.setText("N/A")
                self.desc.setText("Network error")
            reply.deleteLater()
            return

        try:
            data = json.loads(bytes(reply.readAll()).decode("utf-8"))
        except Exception:
            self.temp.setText("N/A")
            self.desc.setText("Parse error")
            reply.deleteLater()
            return

        if kind == "geocode":
            results = data.get("results") or []
            if results:
                r0 = results[0]
                self.lat = r0.get("latitude")
                self.lon = r0.get("longitude")
                # In case the API normalized the name
                norm_name = r0.get("name")
                if norm_name:
                    self.title.setText(f"Weather · {norm_name}")
                self.refresh_weather_only()
            else:
                self.temp.setText("N/A")
                self.desc.setText("Unknown place")
        elif kind == "weather":
            cw = data.get("current_weather", {})
            t = cw.get("temperature")
            w = cw.get("windspeed")
            code = cw.get("weathercode")

            if isinstance(code, int):
                self.icon.setText(_icon_for_code(code))
            else:
                self.icon.setText("❓")

            if t is not None:
                self.temp.setText(f"{t:.0f}°C")
                self.desc.setText(f"Wind {w:.0f} km/h" if w is not None else "")
                self.desc.setFont(QFont("Times New Roman", 20))
            else:
                self.temp.setText("N/A")
                self.desc.setText("")
        reply.deleteLater()
    

