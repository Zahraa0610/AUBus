# client_passenger/ui/passenger_page.py

from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame,
    QLineEdit, QComboBox, QDoubleSpinBox, QTimeEdit, QDateEdit,
    QPushButton, QTableWidget, QTableWidgetItem, QHeaderView
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import UI_buttons


PLACES = [
    "Achrafye", "Aley", "Baabda", "Batroun", "Beqaa", "Choueifat", "Cola",
    "Dbayeh", "Doha", "Dora", "Haret Hreik", "Hazmieh", "Jal El Dib",
    "Jbeil", "Jnah", "Jounieh", "Kaslik", "Mazraa", "Nabatieh",
    "Saida", "Saifi", "Salim Salam", "Sanayeh", "Verdun", "Zouk Mikael"
]


class PassengerPage(QWidget):
    def __init__(self, client=None, passenger_email=None, parent=None):
        super().__init__()

        self.client = client
        self.passenger_email = passenger_email
        self.session = None
        self.main_window = parent  # AccountGeneral window

        self.setWindowTitle("Passenger - AUBus")
        self.setMinimumSize(900, 600)

        # ====== ROOT LAYOUT ======
        root_layout = QVBoxLayout(self)

        # --- Top bar with Back button ---
        top_bar = QHBoxLayout()
        self.back_button = QPushButton("< Back")
        self.back_button.clicked.connect(self.on_back_clicked)
        top_bar.addWidget(self.back_button, alignment=Qt.AlignLeft)
        top_bar.addStretch(1)
        root_layout.addLayout(top_bar)

        # --- Three main columns ---
        columns_layout = QHBoxLayout()
        root_layout.addLayout(columns_layout, stretch=1)

        # LEFT: search panel
        left_frame = self._build_search_panel()
        columns_layout.addWidget(left_frame, stretch=2)

        # MIDDLE: results table
        middle_frame = self._build_results_panel()
        columns_layout.addWidget(middle_frame, stretch=3)

        # RIGHT: passenger info + upcoming ride + history + view map
        right_frame = self._build_status_panel()
        columns_layout.addWidget(right_frame, stretch=2)

    # ------------------------------------------------------------------
    # Left column: search/request filters
    # ------------------------------------------------------------------
    def _build_search_panel(self) -> QFrame:
        frame = QFrame()
        layout = QVBoxLayout(frame)

        frame.setStyleSheet("""
            QFrame {
                background-color: #fde9df;
                padding: 10px;
                border-radius: 10px;
            }
        """)

        title = QLabel("Search for a ride")
        title.setFont(QFont("Courier", 12, QFont.Bold))
        layout.addWidget(title)

        # Driver first name
        self.driver_name_edit = QLineEdit()
        self.driver_name_edit.setPlaceholderText("Driver first name (optional)")
        layout.addWidget(self.driver_name_edit)

        # Direction: Any / From AUB / To AUB
        self.direction_box = QComboBox()
        self.direction_box.addItems(["Any", "From AUB", "To AUB"])
        layout.addWidget(self.direction_box)

        # Place (location from your list)
        self.place_box = QComboBox()
        self.place_box.addItems(PLACES)
        layout.addWidget(self.place_box)

        # Time range
        self.time_from_edit = QTimeEdit()
        self.time_from_edit.setDisplayFormat("HH:mm")
        self.time_from_edit.setToolTip("Earliest time")
        layout.addWidget(self.time_from_edit)

        self.time_to_edit = QTimeEdit()
        self.time_to_edit.setDisplayFormat("HH:mm")
        self.time_to_edit.setToolTip("Latest time")
        layout.addWidget(self.time_to_edit)

        # Date
        self.date_edit = QDateEdit()
        self.date_edit.setDisplayFormat("dd.MM.yyyy")
        self.date_edit.setCalendarPopup(True)
        layout.addWidget(self.date_edit)

        # Min rating (float)
        self.min_rating_spin = QDoubleSpinBox()
        self.min_rating_spin.setRange(0.0, 5.0)
        self.min_rating_spin.setSingleStep(0.5)
        self.min_rating_spin.setPrefix("Min rating: ")
        layout.addWidget(self.min_rating_spin)

        # Search button
        self.search_button = QPushButton("Search")
        self.search_button.setStyleSheet("""
            QPushButton {
                background-color: lightpink;
            }
            QPushButton:hover {
                background-color: pink;
                color: white;
            }
            QPushButton:pressed {
                background-color: pink;
            }
        """)
        layout.addWidget(self.search_button)
        self.search_button.clicked.connect(self.on_search_clicked)

        layout.addStretch(1)
        return frame

    # ------------------------------------------------------------------
    # Middle column: results table
    # ------------------------------------------------------------------
    def _build_results_panel(self) -> QFrame:
        frame = QFrame()
        layout = QVBoxLayout(frame)

        frame.setStyleSheet("""
            QFrame {
                background-color: #fadad9;
                padding: 10px;
                border-radius: 10px;
            }
        """)

        # Sort controls
        sort_layout = QHBoxLayout()
        sort_label = QLabel("Sort by:")
        sort_label.setFont(QFont("Courier", 10))

        self.sort_box = QComboBox()
        self.sort_box.addItems(["Driver name (A–Z)", "Time", "Rating"])

        sort_layout.addWidget(sort_label)
        sort_layout.addWidget(self.sort_box)
        sort_layout.addStretch(1)
        layout.addLayout(sort_layout)

        # Table: Driver | Rating | Time | Info | Request
        self.rides_table = QTableWidget(0, 5)
        self.rides_table.setHorizontalHeaderLabels(
            ["Driver", "Rating", "Time", "Info", "Request"]
        )
        header = self.rides_table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

        layout.addWidget(self.rides_table)

        return frame

    # ------------------------------------------------------------------
    # Right column: passenger info & upcoming ride
    # ------------------------------------------------------------------
    def _build_status_panel(self) -> QFrame:
        frame = QFrame()
        layout = QVBoxLayout(frame)

        frame.setStyleSheet("""
            QFrame {
                background-color: #fde9df;
                padding: 10px;
                border-radius: 10px;
            }
        """)

        # Passenger info
        info_title = QLabel("Passenger")
        info_title.setFont(QFont("Courier", 12, QFont.Bold))
        layout.addWidget(info_title)

        self.name_label = QLabel("Name: (loading)")
        self.rating_label = QLabel("Rating: -")
        self.xp_label = QLabel("XP: 0")

        layout.addWidget(self.name_label)
        layout.addWidget(self.rating_label)
        layout.addWidget(self.xp_label)

        layout.addSpacing(20)

        # Upcoming ride
        upcoming_title = QLabel("Upcoming ride")
        upcoming_title.setFont(QFont("Courier", 12, QFont.Bold))
        layout.addWidget(upcoming_title)

        self.upcoming_info_label = QLabel("No upcoming ride.")
        self.upcoming_info_label.setWordWrap(True)
        layout.addWidget(self.upcoming_info_label)

        # Chat button (disabled for now)
        self.chat_button = QPushButton("Open chat")
        self.chat_button.setEnabled(False)
        layout.addWidget(self.chat_button)

        layout.addSpacing(10)

        # View Map button (stub for future Google Maps integration)
        self.view_map_button = QPushButton("View map")
        self.view_map_button.setEnabled(False)  # enable later when implemented
        self.view_map_button.clicked.connect(self.on_view_map_clicked)
        layout.addWidget(self.view_map_button)

        layout.addSpacing(20)

        # History button
        self.history_button = QPushButton("History")
        layout.addWidget(self.history_button)

        layout.addStretch(1)
        return frame

    # ------------------------------------------------------------------
    # Slots / logic
    # ------------------------------------------------------------------
    def on_back_clicked(self):
        """Return to the general account page."""
        if self.main_window is not None:
            UI_buttons.onClickGBB(self, self.main_window)

    def on_search_clicked(self):
        """Collect filters and ask the passenger client for matching rides."""
        if self.client is None:
            print("No passenger client set")
            return

        driver_name = self.driver_name_edit.text().strip()
        direction_text = self.direction_box.currentText()
        place = self.place_box.currentText()

        # Map direction + place to origin/destination
        if direction_text == "From AUB":
            origin = "AUB"
            destination = place
        elif direction_text == "To AUB":
            origin = place
            destination = "AUB"
        else:
            origin = place
            destination = "AUB"

        time_from = self.time_from_edit.time().toString("HH:mm")
        time_to = self.time_to_edit.time().toString("HH:mm")
        date_str = self.date_edit.date().toString("yyyy-MM-dd")
        min_rating = float(self.min_rating_spin.value())

        # Call passenger client; assumes search_rides includes driver_first_name
        rides = self.client.search_rides(
            origin=origin,
            destination=destination,
            time_from=time_from,
            time_to=time_to,
            min_rating=min_rating,
            driver_first_name=driver_name,
            date=date_str,
            direction=direction_text,
        )

        self._populate_results_table(rides)

    def _populate_results_table(self, rides):
        """Fill the results table with a list of Ride dicts."""
        self.rides_table.setRowCount(0)

        for ride in rides:
            row = self.rides_table.rowCount()
            self.rides_table.insertRow(row)

            driver_name = str(ride.get("driver_first_name", ""))
            rating = float(ride.get("driver_rating", 0.0))
            time_str = str(ride.get("time", ""))

            # Column 0: Driver name
            self.rides_table.setItem(row, 0, QTableWidgetItem(driver_name))
            # Column 1: Rating (float)
            self.rides_table.setItem(row, 1, QTableWidgetItem(f"{rating:.1f}"))
            # Column 2: Time
            self.rides_table.setItem(row, 2, QTableWidgetItem(time_str))

            ride_id = ride.get("ride_id", "")

            # Column 3: Info button
            info_btn = QPushButton("Info")
            info_btn.clicked.connect(
                lambda _, rid=ride_id: self.on_info_clicked(rid)
            )
            self.rides_table.setCellWidget(row, 3, info_btn)

            # Column 4: Request button (for now just prints; later will call RequestBooking)
            req_btn = QPushButton("Request")
            req_btn.clicked.connect(
                lambda _, rid=ride_id: self.on_request_clicked(rid)
            )
            self.rides_table.setCellWidget(row, 4, req_btn)

    def on_info_clicked(self, ride_id: str):
        """Open driver info page (to be implemented later)."""
        print("Info clicked:", ride_id)
        # later: open your friend's driver profile window here

    def on_request_clicked(self, ride_id: str):
        """Send booking request for this ride (to be wired to RequestBooking)."""
        print("Request clicked:", ride_id)
        # later: self.client.request_booking(ride_id, self.passenger_email)

    def on_view_map_clicked(self):
        """Stub for opening a map with the route (to implement later)."""
        print("View map clicked (not implemented yet)")
        # later: open a QWebEngineView or external browser with Google Maps
