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

        # LEFT: request form panel
        left_frame = self._build_request_panel()
        columns_layout.addWidget(left_frame, stretch=2)

        # MIDDLE: offers table (drivers who accepted)
        middle_frame = self._build_offers_panel()
        columns_layout.addWidget(middle_frame, stretch=3)

        # RIGHT: passenger info + upcoming ride + history + map
        right_frame = self._build_status_panel()
        columns_layout.addWidget(right_frame, stretch=2)

    # ------------------------------------------------------------------
    # Left column: request filters (form sent to drivers)
    # ------------------------------------------------------------------
    def _build_request_panel(self) -> QFrame:
        frame = QFrame()
        layout = QVBoxLayout(frame)

        frame.setStyleSheet("""
            QFrame {
                background-color: #fde9df;
                padding: 10px;
                border-radius: 10px;
            }
        """)

        title = QLabel("Request a ride")
        title.setFont(QFont("Courier", 12, QFont.Bold))
        layout.addWidget(title)

        # Driver first name (optional filter)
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

        # Request button
        self.request_button = QPushButton("Request")
        self.request_button.setStyleSheet("""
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
        layout.addWidget(self.request_button)
        self.request_button.clicked.connect(self.on_request_clicked)

        layout.addStretch(1)
        return frame

    # ------------------------------------------------------------------
    # Middle column: offers table (drivers who accepted)
    # ------------------------------------------------------------------
    def _build_offers_panel(self) -> QFrame:
        frame = QFrame()
        layout = QVBoxLayout(frame)

        frame.setStyleSheet("""
            QFrame {
                background-color: #fadad9;
                padding: 10px;
                border-radius: 10px;
            }
        """)

        # Top bar: "Offers" + refresh button + (optional) sort box
        top_row = QHBoxLayout()

        offers_label = QLabel("Drivers who accepted your request")
        offers_label.setFont(QFont("Courier", 10, QFont.Bold))

        self.sort_box = QComboBox()
        self.sort_box.addItems(["Driver name (A–Z)", "Time", "Rating"])

        self.refresh_offers_button = QPushButton("Refresh offers")
        self.refresh_offers_button.setStyleSheet("""
            QPushButton {
                background-color: white;
            }
            QPushButton:hover {
                background-color: #f5c1c8;
            }
        """)
        self.refresh_offers_button.clicked.connect(self.on_refresh_offers_clicked)

        top_row.addWidget(offers_label)
        top_row.addStretch(1)
        top_row.addWidget(self.sort_box)
        top_row.addWidget(self.refresh_offers_button)

        layout.addLayout(top_row)

        # Table: Driver | Rating | Time | Info | Accept
        self.rides_table = QTableWidget(0, 5)
        self.rides_table.setHorizontalHeaderLabels(
            ["Driver", "Rating", "Time", "Info", "Accept"]
        )
        header = self.rides_table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

        layout.addWidget(self.rides_table)

        return frame

    # ------------------------------------------------------------------
    # Right column: passenger info, upcoming ride, map, history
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

        # Chat button (disabled until a driver is chosen)
        self.chat_button = QPushButton("Open chat")
        self.chat_button.setEnabled(False)
        layout.addWidget(self.chat_button)

        layout.addSpacing(10)

        # View Map button (disabled until a driver is chosen)
        self.view_map_button = QPushButton("View map")
        self.view_map_button.setEnabled(False)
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

    # ----- 1) Request is sent to drivers -----
    def on_request_clicked(self):
        """
        Passenger submits the ride request form.
        This sends the request to the server, which forwards it to matching drivers.
        List will NOT be shown now; only drivers who accept will appear later.
        """
        if self.client is None or self.passenger_email is None:
            print("No passenger client or email")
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

        # ---- call PassengerClient to send request ----
        # You must implement send_ride_request(...) on PassengerClient.
        try:
            ok = self.client.send_ride_request(
                origin=origin,
                destination=destination,
                time_from=time_from,
                time_to=time_to,
                min_rating=min_rating,
                driver_first_name=driver_name,
                date=date_str,
                direction=direction_text,
                passenger_email=self.passenger_email,
            )
        except AttributeError:
            # If send_ride_request is not implemented yet
            print("send_ride_request() not implemented on PassengerClient")
            ok = False

        if ok:
            print("Ride request sent. Waiting for drivers to accept...")
            self.upcoming_info_label.setText(
                "Request sent.\nWaiting for drivers to accept..."
            )
        else:
            print("Failed to send ride request.")
            self.upcoming_info_label.setText(
                "Failed to send request. Please try again."
            )

    # ----- 2) Refresh accepted drivers list -----
    def on_refresh_offers_clicked(self):
        """
        Ask server which drivers accepted the request (MyBookings).
        Only show bookings with status == 'accepted'.
        """
        if self.client is None or self.passenger_email is None:
            print("No passenger client or email")
            return

        try:
            bookings = self.client.my_bookings(self.passenger_email)
        except AttributeError:
            print("my_bookings() not implemented on PassengerClient")
            bookings = []

        accepted = [b for b in bookings if b.get("status") == "accepted"]
        self._populate_offers_table(accepted)

    def _populate_offers_table(self, bookings):
        """
        Fill the table with bookings where drivers accepted.
        Each row = one driver, with 'Accept' button for passenger to choose.
        """
        self.rides_table.setRowCount(0)

        for booking in bookings:
            row = self.rides_table.rowCount()
            self.rides_table.insertRow(row)

            # These keys depend on how your server builds MyBookingsReply.
            driver_name = str(booking.get("driver_first_name", "Driver"))
            rating = float(booking.get("driver_rating", 0.0))
            time_str = str(booking.get("time", ""))
            date_str = str(booking.get("date", ""))

            self.rides_table.setItem(row, 0, QTableWidgetItem(driver_name))
            self.rides_table.setItem(row, 1, QTableWidgetItem(f"{rating:.1f}"))
            self.rides_table.setItem(row, 2, QTableWidgetItem(f"{date_str} {time_str}"))

            booking_id = booking.get("booking_id", "")

            info_btn = QPushButton("Info")
            info_btn.clicked.connect(
                lambda _, bid=booking_id: self.on_info_clicked(bid)
            )
            self.rides_table.setCellWidget(row, 3, info_btn)

            accept_btn = QPushButton("Accept")
            accept_btn.clicked.connect(
                lambda _, bid=booking_id: self.on_accept_clicked(bid)
            )
            self.rides_table.setCellWidget(row, 4, accept_btn)

    # ----- 3) Passenger chooses one driver (Accept) -----
    def on_accept_clicked(self, booking_id: str):
        """
        Passenger accepts one of the accepting drivers as the final choice.
        After this: show upcoming ride + enable chat/map.
        """
        if self.client is None or self.passenger_email is None:
            return

        print("Passenger accepted booking:", booking_id)

        try:
            reply = self.client.request_booking(booking_id, self.passenger_email)
        except AttributeError:
            print("request_booking() not implemented on PassengerClient")
            reply = {"ok": False}

        ok = reply.get("ok", False)

        if not ok:
            print("Could not confirm booking:", reply)
            return

        # Update right panel – in the future you can fetch full details again
        self.upcoming_info_label.setText(
            f"Upcoming ride confirmed.\nBooking ID: {booking_id}"
        )

        # Enable chat and map
        self.chat_button.setEnabled(True)
        self.view_map_button.setEnabled(True)

    # ----- misc buttons -----
    def on_info_clicked(self, booking_id: str):
        """Open driver info page (to be implemented later)."""
        print("Info clicked for booking:", booking_id)
        # later: open your friend's driver profile window here

    def on_view_map_clicked(self):
        """Stub for opening a map with the route (to implement later)."""
        print("View map clicked (not implemented yet)")
        # later: open a QWebEngineView or external browser with Google Maps
