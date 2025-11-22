# client_passenger/ui/passenger_page.py

from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame,
    QLineEdit, QComboBox, QDoubleSpinBox, QTimeEdit, QDateEdit,
    QPushButton, QTableWidget, QTableWidgetItem, QHeaderView,QMessageBox
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import UI_buttons
from RatingStars import RatingStars
from PyQt5.QtGui import QDesktopServices
from PyQt5.QtCore import QUrl
from chatWindow import chatWindow
from client_passenger.gui.map_window import MapWindow
from p2p_chat import P2PChatNode



PLACES = [
    "Achrafye", "Aley", "Baabda", "Batroun", "Beqaa", "Choueifat", "Cola",
    "Dbayeh", "Doha", "Dora", "Haret Hreik", "Hazmieh", "Jal El Dib",
    "Jbeil", "Jnah", "Jounieh", "Kaslik", "Mazraa", "Nabatieh",
    "Saida", "Saifi", "Salim Salam", "Sanayeh", "Verdun", "Zouk Mikael"
]


class PassengerPage(QWidget):
    def __init__(self, client=None, passenger_email=None, parent=None, display_name=None, xp_balance=0, passenger_rating=None):
        super().__init__()

        self.client = client
        self.passenger_email = passenger_email
        self.session = None
        self.main_window = parent  # AccountGeneral window
        self.display_name= display_name or "loading"
        self.xp_balance=xp_balance
        self.passenger_rating = passenger_rating
        self._current_bookings = {}
        self._last_confirmed_booking_id = None


        self.setWindowTitle("Passenger - AUBus")
        self.setMinimumSize(900, 600)

        root_layout = QVBoxLayout(self)

        #back button
        top_bar = QHBoxLayout()
        self.back_button = QPushButton("< Back")
        self.back_button.clicked.connect(self.on_back_clicked)
        top_bar.addWidget(self.back_button, alignment=Qt.AlignLeft)
        top_bar.addStretch(1)
        root_layout.addLayout(top_bar)

        
        columns_layout = QHBoxLayout()
        root_layout.addLayout(columns_layout, stretch=1)

        #left panel(parameters)
        left_frame = self._build_request_panel()
        columns_layout.addWidget(left_frame, stretch=2)

        # middle(list panel)
        middle_frame = self._build_offers_panel()
        columns_layout.addWidget(middle_frame, stretch=3)

        # right(info+history+map)
        right_frame = self._build_status_panel()
        columns_layout.addWidget(right_frame, stretch=2)

    #left extended 
    def _build_request_panel(self):
        frame = QFrame()
        layout = QVBoxLayout(frame)

        frame.setStyleSheet("""
            QFrame {
                background-color: #fde9df;
                padding: 18px;
                border-radius: 16px;
            }
            QLineEdit, QComboBox, QTimeEdit, QDateEdit, QDoubleSpinBox {
                background-color: #fff6f8;
                border: 1px solid #f5c1c8;
                border-radius: 8px;
                padding: 4px 8px;
            }
            QLineEdit:focus, QComboBox:focus, QTimeEdit:focus,
            QDateEdit:focus, QDoubleSpinBox:focus {
                border: 1px solid #f08ca5;
                outline: none;
            }
            QPushButton#requestButton {
                background-color: #f08ca5;
                color: white;
                border-radius: 10px;
                padding: 6px 0;
            }
            QPushButton#requestButton:hover {
                background-color: #ff9eb6;
            }
            QPushButton#requestButton:pressed {
                background-color: #e87898;
            }
        """)

        title = QLabel("Request a ride")
        title.setFont(QFont("Courier", 14, QFont.Bold))
        layout.addWidget(title)
        layout.addSpacing(4)

        """subtitle = QLabel("Tell us what you need and we’ll find matching drivers.")
        subtitle.setWordWrap(True)
        subtitle.setStyleSheet("color: #6b6b6b;")
        subtitle.setFont(QFont("Courier", 9))
        layout.addWidget(subtitle)
        layout.addSpacing(10)"""

        # Driver first name (optional filter)
        driver_label = QLabel("Driver first name (optional)")
        layout.addWidget(driver_label)
        self.driver_name_edit = QLineEdit()
        layout.addWidget(self.driver_name_edit)

        # Direction
        direction_label = QLabel("Direction")
        layout.addWidget(direction_label)
        self.direction_box = QComboBox()
        self.direction_box.addItems(["Any", "From AUB", "To AUB"])
        layout.addWidget(self.direction_box)

        # Place
        place_label = QLabel("Area")
        layout.addWidget(place_label)
        self.place_box = QComboBox()
        self.place_box.addItems(PLACES)
        layout.addWidget(self.place_box)

        # Time range
        time_label = QLabel("Time window")
        layout.addWidget(time_label)

        time_row = QHBoxLayout()
        self.time_from_edit = QTimeEdit()
        self.time_from_edit.setDisplayFormat("HH:mm")
        self.time_from_edit.setToolTip("Earliest time")

        self.time_to_edit = QTimeEdit()
        self.time_to_edit.setDisplayFormat("HH:mm")
        self.time_to_edit.setToolTip("Latest time")

        time_row.addWidget(self.time_from_edit)
        dash = QLabel("to")
        dash.setAlignment(Qt.AlignCenter)
        time_row.addWidget(dash)
        time_row.addWidget(self.time_to_edit)
        layout.addLayout(time_row)

        # Date
        date_label = QLabel("Date")
        layout.addWidget(date_label)
        self.date_edit = QDateEdit()
        self.date_edit.setDisplayFormat("dd.MM.yyyy")
        self.date_edit.setCalendarPopup(True)
        layout.addWidget(self.date_edit)

        # Min rating
        rating_label = QLabel("Minimum driver rating")
        layout.addWidget(rating_label)
        self.min_rating_spin = QDoubleSpinBox()
        self.min_rating_spin.setRange(0.0, 5.0)
        self.min_rating_spin.setSingleStep(0.5)
        self.min_rating_spin.setDecimals(1)
        layout.addWidget(self.min_rating_spin)

        layout.addSpacing(10)

        # Request button
        self.request_button = QPushButton("Request")
        self.request_button.setObjectName("requestButton")
        self.request_button.clicked.connect(self.on_request_clicked)
        layout.addWidget(self.request_button)

        layout.addStretch(1)
        return frame


    #middle extended
    def _build_offers_panel(self) -> QFrame:
        frame = QFrame()
        layout = QVBoxLayout(frame)

        frame.setStyleSheet("""
            QFrame {
                background-color: #fadad9;
                padding: 10px;
                border-radius: 16px;
            }
            QPushButton#refreshButton {
                background-color: #fdfdfd;
                border-radius: 10px;
                border: 1px solid #e0dede;
                padding: 4px 10px;
            }
            QPushButton#refreshButton:hover {
                background-color: #f7f4f4;
            }
            QPushButton#refreshButton:pressed {
                background-color: #ece7e7;
            }
            QComboBox#sortCombo {
                background-color: #fdfdfd;
                border-radius: 10px;
                border: 1px solid #e0dede;
                padding: 2px 8px;
            }
            QComboBox#sortCombo::drop-down {
                border: none;
            }
            QTableWidget {
                background-color: #fadad9;
                border: none;
                gridline-color: #f2b9c4;
            }
        """)

        #upper part
        top_row = QHBoxLayout()

        offers_label = QLabel("Drivers who accepted your request")
        offers_label.setFont(QFont("Courier", 10, QFont.Bold))

        self.sort_box = QComboBox()
        self.sort_box.addItems(["Driver name (A–Z)", "Time", "Rating"])
        self.sort_box.setObjectName("sortCombo")
        self.sort_box.currentIndexChanged.connect(self.on_sort_changed)

        self.refresh_offers_button = QPushButton("Refresh offers")
        self.refresh_offers_button.setObjectName("refreshButton")
        self.refresh_offers_button.clicked.connect(self.on_refresh_offers_clicked)

        top_row.addWidget(offers_label)
        top_row.addStretch(1)
        top_row.addWidget(self.sort_box)
        top_row.addWidget(self.refresh_offers_button)

        layout.addLayout(top_row)

        
        self.rides_table = QTableWidget(0, 5)
        self.rides_table.setHorizontalHeaderLabels(
            ["Driver", "Rating", "Time", "Info", "Accept"]
        )

        header = self.rides_table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        header.setVisible(False)               # 🔸 hides the white header bar

        self.rides_table.verticalHeader().setVisible(False)

        self.rides_table.setSortingEnabled(True)

        layout.addWidget(self.rides_table)

        return frame

    #right extended
    def _build_status_panel(self) -> QFrame:
        frame = QFrame()
        layout = QVBoxLayout(frame)

        frame.setStyleSheet("""
            QFrame {
                background-color: #fde9df;
                padding: 10px;
                border-radius: 10px;
            }
            QPushButton#secondaryButton {
                background-color: #fdfdfd;
                border-radius: 12px;
                border: 1px solid #e0dede;
                padding: 6px 0;
            }
            QPushButton#secondaryButton:hover {
                background-color: #f7f4f4;
            }
            QPushButton#secondaryButton:pressed {
                background-color: #ece7e7;
            }
            QPushButton#secondaryButton:disabled {
                background-color: #f5f3f3;
                color: #aaaaaa;
                border: 1px solid #e7e2e2;
            }
        """)

        # Passenger info
        info_title = QLabel("Passenger")
        info_title.setFont(QFont("Courier", 12, QFont.Bold))
        layout.addWidget(info_title)

        # Name
        self.name_label = QLabel(f"Name: {self.display_name}")
        layout.addWidget(self.name_label)

        # Stars rating
        rating_value = self.passenger_rating if self.passenger_rating is not None else 0.0
        self.rating_stars = RatingStars(rating_value, star_size=22, color="#c65c69")
        layout.addWidget(self.rating_stars)

        # XP
        self.xp_label = QLabel(f"XP: {self.xp_balance}")
        layout.addWidget(self.xp_label)

        layout.addSpacing(20)

        # Upcoming ride
        upcoming_title = QLabel("Upcoming ride")
        upcoming_title.setFont(QFont("Courier", 12, QFont.Bold))
        layout.addWidget(upcoming_title)

        self.upcoming_info_label = QLabel("No upcoming ride.")
        self.upcoming_info_label.setWordWrap(True)
        layout.addWidget(self.upcoming_info_label)

        layout.addSpacing(10)

        # Chat button (disabled until a driver is chosen)
        self.chat_button = QPushButton("Open chat")
        self.chat_button.setEnabled(False)
        self.chat_button.setObjectName("secondaryButton")
        self.chatWindow=None
        self.chat_button.clicked.connect(lambda: self.open_chat())
        layout.addWidget(self.chat_button)

        layout.addSpacing(8)

        # View Map button (disabled until a driver is chosen)
        self.view_map_button = QPushButton("View map")
        self.view_map_button.setEnabled(False)
        self.view_map_button.setObjectName("secondaryButton")
        self.view_map_button.clicked.connect(self.on_view_map_clicked)
        layout.addWidget(self.view_map_button)

        layout.addSpacing(8)

        # History button
        self.history_button = QPushButton("History")
        self.history_button.setObjectName("secondaryButton")
        layout.addWidget(self.history_button)
        self.history_button.clicked.connect(self.on_history_clicked)


        layout.addStretch(1)
        return frame



    #buttons
    def on_back_clicked(self):
        """Return to the general account page."""
        if self.main_window is not None:
            UI_buttons.onClickGBB(self, self.main_window)

    
    def on_request_clicked(self):
        """
        Passenger submits the ride request form.
        This sends the request to the server, which forwards it to matching drivers.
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

    # refresh button
    def on_refresh_offers_clicked(self):
        """
        show bookings with status == 'accepted'.
        """
        if self.client is None or self.passenger_email is None:
            print("No passenger client or email")
            return

        try:
            print("trying to refresh offers")
            bookings = self.client.my_bookings(self.passenger_email)
            print("successfully refreshed offers")

        except AttributeError:
            print("my_bookings() not implemented on PassengerClient")
            bookings = []

        accepted = [b for b in bookings if b.get("status") == "accepted"]
        self._populate_offers_table(accepted)
    

    def _populate_offers_table(self, bookings):
        """
        Each row = one driver, with 'Accept' button for passenger to choose.
        """
        self.rides_table.setRowCount(0)
        # remember current bookings by id
        self._current_bookings = {b.get("booking_id", ""): b for b in bookings}

        for booking in bookings:
            row = self.rides_table.rowCount()
            self.rides_table.insertRow(row)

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

        # re-apply current sort whenever we repopulate
        self.on_sort_changed(self.sort_box.currentIndex())


    def on_accept_clicked(self, booking_id: str):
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

        # Remember which booking we confirmed
        self._last_confirmed_booking_id = booking_id

        self.upcoming_info_label.setText(
            f"Upcoming ride confirmed.\nBooking ID: {booking_id}"
        )

        self.chat_button.setEnabled(True)
        self.view_map_button.setEnabled(True)


    
    def on_info_clicked(self, booking_id: str):
        """Show pink-styled details about this ride."""
        booking = self._current_bookings.get(booking_id)
        if not booking:
            print("No booking data for", booking_id)
            return

        driver = booking.get("driver_first_name", "Driver")
        rating = booking.get("driver_rating", "-")
        origin = booking.get("origin", "?")
        destination = booking.get("destination", "?")
        date = booking.get("date", "")
        time = booking.get("time", "")
        notes = booking.get("notes", "")

        text = (
            f"Driver: {driver}\n"
            f"Rating: {rating}\n"
            f"From: {origin}\n"
            f"To: {destination}\n"
            f"Date: {date}  Time: {time}\n"
            f"Notes: {notes}"
        )

        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Information)
        msg.setWindowTitle("Ride details")
        msg.setText(text)

        msg.setStyleSheet("""
            QMessageBox {
                background-color: #fde9df;
            }
            QMessageBox QLabel {
                color: #333333;
                font-size: 11pt;
            }
            QMessageBox QPushButton {
                background-color: #f08ca5;
                color: white;
                border-radius: 8px;
                padding: 4px 12px;
            }
            QMessageBox QPushButton:hover {
                background-color: #ff9eb6;
            }
            QMessageBox QPushButton:pressed {
                background-color: #e87898;
            }
        """)

        msg.exec_()



    def on_view_map_clicked(self):
        """Stub for opening a map with the route (to implement later)."""
        print("View map clicked (not implemented yet)")
        # later: open a QWebEngineView or external browser with Google Maps
    
    def on_sort_changed(self,index:int):
        """
        0:driver(A to Z)
        1:Time
        2: Rating(high->low)
        """
        if self.rides_table.rowCount()==0:
            return
        if index==0:
            self.rides_table.sortItems(0, Qt.AscendingOrder)
        elif index==1:
            self.rides_table.sortItems(2, Qt.AscendingOrder)
        elif index==2:
            self.rides_table.sortItems(1, Qt.DescendingOrder)

    def on_history_clicked(self):
        """Show a simple history of all bookings for this passenger."""
        if self.client is None or self.passenger_email is None:
            return

        try:
            bookings = self.client.my_bookings(self.passenger_email)
        except AttributeError:
            print("my_bookings() not implemented on PassengerClient")
            return

        if not bookings:
            msg = QMessageBox(self)
            msg.setWindowTitle("Ride history")
            msg.setText("You have no bookings yet.")
            msg.exec_()
            return

        lines = []
        for b in bookings:
            date = b.get("date", "")
            time = b.get("time", "")
            origin = b.get("origin", "?")
            dest = b.get("destination", "?")
            status = b.get("status", "")
            lines.append(f"{date} {time}  {origin} → {dest}  [{status}]")

        text = "\n".join(lines)

        msg = QMessageBox(self)
        msg.setWindowTitle("Ride history")
        msg.setText(text)
        msg.setStyleSheet("""
            QMessageBox {
                background-color: #fde9df;
            }
            QMessageBox QLabel {
                color: #333333;
                font-size: 10pt;
            }
            QMessageBox QPushButton {
                background-color: #f08ca5;
                color: white;
                border-radius: 8px;
                padding: 4px 12px;
            }
            QMessageBox QPushButton:hover {
                background-color: #ff9eb6;
            }
            QMessageBox QPushButton:pressed {
                background-color: #e87898;
            }
        """)
        msg.exec_()
    def on_view_map_clicked(self):
        """Open Google Maps inside the app."""
        from client_passenger.gui.map_window import MapWindow

        if not self._last_confirmed_booking_id:
            print("No confirmed booking")
            return

        booking = self._current_bookings.get(self._last_confirmed_booking_id)
        if not booking:
            print("Booking not found for map")
            return

        origin = booking.get("origin", "")
        destination = booking.get("destination", "")

        if not origin or not destination:
            print("Missing origin or destination")
            return

        self.map_window = MapWindow(origin, destination, parent=self)
        self.map_window.show()

    def open_chat(self):
        if not self._last_confirmed_booking_id:
            print("No confirmed booking to chat about.")
            return

        booking = self._current_bookings.get(self._last_confirmed_booking_id)
        if not booking:
            print("Booking not found for chat.")
            return

        driver_email = booking.get("driver_email")
        ride_id = booking.get("ride_id")

        if not driver_email or not ride_id:
            print("Missing driver_email or ride_id for chat.")
            return

        if self.client is None:
            print("No PassengerClient; cannot request chat info.")
            return

        # 1) Ask server for driver's IP
        info = self.client.request_chat_info(driver_email)
        if not info:
            print("Could not get chat peer info from server.")
            return

        driver_ip = info.get("peer_ip")
        if not driver_ip:
            print("No peer_ip in chat info:", info)
            return

        # 2) Create our P2P node (passenger side) and connect to driver
        if not hasattr(self, "p2p_node"):
            self.p2p_node = P2PChatNode(listen_port=6001)  # passenger’s listen port (can be anything)
            self.p2p_node.start_listener()

        # For now we assume driver listens on port 6002
        driver_port = 6002
        try:
            self.p2p_node.connect_to_peer(driver_ip, driver_port)
        except Exception as e:
            print("Failed to connect to driver peer:", e)
            return

        # 3) Open chat window
        self.chat = chatWindow(
            p2p_node=self.p2p_node,
            my_email=self.passenger_email,
            peer_email=driver_email,
            ride_id=ride_id
        )
        self.chat.show()


