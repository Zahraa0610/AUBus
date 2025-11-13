# passenger_page.py
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QSpinBox,
    QPushButton, QComboBox, QTableWidget, QTableWidgetItem, QFrame,
    QMessageBox
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from typing import List, Dict, Any
from passenger_client import NetworkClient  # backend client


class passenger_page(QWidget):
    """
    Passenger search & booking window.
    - Top bar:  ← Back  |  Title  |  History
    - Filter card: Direction (To/From AUB), Place, Time window, Min rating, Sort, Search
    - Results card: Table of rides
    - Booking bar: seats / solo / pay by / XP check / request seat
    """

    def __init__(self, user_email: str, client: NetworkClient):
        super().__init__()
        self.user_email = user_email          # keep current user
        self.client = client                  # backend API

        # ===== Top bar (Back + Title + History) =====
        top_bar = QHBoxLayout()

        self.back_btn = QPushButton("← Back")
        self.back_btn.setStyleSheet(self._btn_css())
        self.back_btn.clicked.connect(self._on_back_clicked)   # placeholder for now

        self.title = QLabel("Passenger - Find a Ride")
        self.title.setFont(QFont("Raleway", 28, QFont.Bold))

        self.title.setAlignment(Qt.AlignCenter)

        self.history_btn = QPushButton("History")
        self.history_btn.setStyleSheet(self._btn_css())
        self.history_btn.clicked.connect(self._on_history_clicked)  # placeholder for now

        top_bar.addWidget(self.back_btn)
        top_bar.addWidget(self.title, 1)  # stretch=1 to keep title centered
        top_bar.addWidget(self.history_btn)

        # ===== Filter card =====
        self.filter_card = QFrame()
        self.filter_card.setStyleSheet("QFrame{background-color:#fde9df; padding:10px;}")
        frow = QHBoxLayout(self.filter_card)

        # Direction (decides ORIGIN/DEST mapping)
        self.direction = QComboBox()
        self.direction.addItems(["To AUB", "From AUB"])
        frow.addWidget(QLabel("Direction:"))
        frow.addWidget(self.direction)

        # Places (Title Case for UI; we will send to backend as lowercase)
        places_display = [
            "Achrafye", "Aley", "Baabda", "Batroun", "Beqaa", "Choueifat", "Cola",
            "Dbayeh", "Doha", "Dora", "Haret Hreik", "Hazmieh", "Jal El Dib",
            "Jbeil", "Jnah", "Jounieh", "Kaslik", "Mazraa", "Nabatieh",
            "Saida", "Saifi", "Salim Salam", "Sanayeh", "Verdun", "Zouk Mikael"
        ]
        self.place = QComboBox()
        self.place.addItems(places_display)
        frow.addWidget(QLabel("Place:"))
        frow.addWidget(self.place)

        # Time window (kept)
        self.t_from = QLineEdit()
        self.t_from.setPlaceholderText("From HH:MM")
        self.t_from.setText("08:00")

        self.t_to = QLineEdit()
        self.t_to.setPlaceholderText("To HH:MM")
        self.t_to.setText("10:00")

        frow.addWidget(QLabel("Time:"))
        frow.addWidget(self.t_from)
        frow.addWidget(QLabel("→"))
        frow.addWidget(self.t_to)

        # Minimum rating + Sort
        self.min_rating = QLineEdit()
        self.min_rating.setPlaceholderText("Min ★ e.g., 4.0")
        self.min_rating.setText("4.5")

        self.sort_by = QComboBox()
        self.sort_by.addItems(["Rating", "Time", "Price"])

        frow.addWidget(QLabel("Min ★:"))
        frow.addWidget(self.min_rating)
        frow.addWidget(QLabel("Sort:"))
        frow.addWidget(self.sort_by)

        # Search button
        self.search_btn = QPushButton("Search")
        self.search_btn.setStyleSheet(self._btn_css())
        self.search_btn.clicked.connect(self._on_search_clicked)
        frow.addWidget(self.search_btn)

        # ===== Results table =====
        self.table_card = QFrame()
        self.table_card.setStyleSheet("QFrame{background-color:#fde9df; padding:10px;}")
        self.results = QTableWidget(0, 10)
        self.results.setHorizontalHeaderLabels([
            "Driver", "Rating", "Trips", "Origin", "Destination", "Date", "Time", "Seats", "Price", "Notes"
        ])
        self.results.setSelectionBehavior(self.results.SelectRows)
        self.results.setEditTriggers(self.results.NoEditTriggers)
        tlay = QVBoxLayout(self.table_card)
        tlay.addWidget(self.results)

        # ===== Booking bar =====
        self.book_card = QFrame()
        self.book_card.setStyleSheet("QFrame{background-color:#fde9df; padding:10px;}")
        brow = QHBoxLayout(self.book_card)

        self.seats = QSpinBox()
        self.seats.setRange(1, 6)

        self.solo = QComboBox()
        self.solo.addItems(["No", "Yes (alone)"])

        self.pay = QComboBox()
        self.pay.addItems(["Money", "XP"])

        self.xp_btn = QPushButton("Check my XP")
        self.xp_btn.setStyleSheet(self._btn_css())
        self.xp_btn.clicked.connect(self._on_check_xp)

        self.xp_label = QLabel("XP: ?")

        self.book_btn = QPushButton("Request seat")
        self.book_btn.setStyleSheet(self._btn_css())
        self.book_btn.clicked.connect(self._on_request_clicked)

        for w in [QLabel("Seats:"), self.seats, QLabel("Solo:"), self.solo, QLabel("Pay by:"), self.pay,
                  self.xp_btn, self.xp_label, self.book_btn]:
            brow.addWidget(w)

        # ===== Root layout =====
        root = QVBoxLayout(self)
        root.addLayout(top_bar)          # NEW: top bar with Back + History
        root.addWidget(self.filter_card)
        root.addWidget(self.table_card)
        root.addWidget(self.book_card)

        self.setWindowTitle("AUBUS – Passenger")
        self.setGeometry(480, 560, 980, 720)

    # ----- Styling helper -----
    def _btn_css(self) -> str:
        return (
            "QPushButton { background-color: lightpink; }"
            "QPushButton:hover { background-color: pink; color: white; }"
            "QPushButton:pressed { background-color: pink; }"
        )

    # ----- Parsing helpers -----
    def _parse_min_rating(self) -> float:
        txt = self.min_rating.text().strip()
        try:
            v = float(txt) if txt else 0.0
        except Exception:
            v = 0.0
        return max(0.0, min(5.0, v))

    def _selected_ride_id(self) -> str:
        items = self.results.selectedItems()
        if not items:
            return ""
        first = self.results.item(items[0].row(), 0)
        return first.data(Qt.UserRole) or ""

    # ====== Search handler (maps Direction + Place to origin/dest) ======
    def _on_search_clicked(self) -> None:
        dir_choice = self.direction.currentText()   # "To AUB" or "From AUB"
        # Display is Title Case; backend expects lowercase:
        p_display = self.place.currentText().strip()
        p_value = p_display.lower()

        t_from = (self.t_from.text().strip() or "00:00")
        t_to   = (self.t_to.text().strip() or "23:59")

        # Map origin/destination based on direction
        if dir_choice == "To AUB":
            origin, destination = p_value, "AUB"
        else:  # "From AUB"
            origin, destination = "AUB", p_value

        # Call backend (no date – send empty string)
        try:
            reply = self.client.search_rides(
                origin=origin, destination=destination, date="",
                time_from=t_from, time_to=t_to, min_rating=self._parse_min_rating()
            )
        except Exception as e:
            QMessageBox.warning(self, "Search failed", f"Could not contact server.\n{e}")
            return

        rides = reply.get("Rides", []) if isinstance(reply, dict) else []
        self._show_results(rides)

    # ----- Render results in table -----
    def _show_results(self, rides: List[Dict[str, Any]]) -> None:
        key = self.sort_by.currentText()
        if key == "Rating":
            rides = sorted(
                rides,
                key=lambda d: (
                    -float(d.get("DriverRating", 0.0)),
                    -int(d.get("DriverCompletedTrips", 0))
                )
            )
        elif key == "Time":
            rides = sorted(
                rides,
                key=lambda d: (d.get("Date", ""), d.get("Time", ""))
            )
        elif key == "Price":
            rides = sorted(rides, key=lambda d: float(d.get("Price", 0.0)))

        self.results.setRowCount(0)
        for d in rides:
            row = self.results.rowCount()
            self.results.insertRow(row)

            # Visible cells
            self.results.setItem(row, 0, QTableWidgetItem(d.get("DriverFirstName", "")))
            self.results.setItem(row, 1, QTableWidgetItem(f"{float(d.get('DriverRating', 0.0)):.1f}★"))
            self.results.setItem(row, 2, QTableWidgetItem(str(d.get("DriverCompletedTrips", 0))))
            self.results.setItem(row, 3, QTableWidgetItem(d.get("Origin", "")))
            self.results.setItem(row, 4, QTableWidgetItem(d.get("Destination", "")))
            self.results.setItem(row, 5, QTableWidgetItem(d.get("Date", "")))
            self.results.setItem(row, 6, QTableWidgetItem(d.get("Time", "")))

            seats = f"{int(d.get('SeatsAvailable', 0))}/{int(d.get('SeatsTotal', 0))}"
            self.results.setItem(row, 7, QTableWidgetItem(seats))

            self.results.setItem(row, 8, QTableWidgetItem(f"{float(d.get('Price', 0.0)):.2f}"))
            self.results.setItem(row, 9, QTableWidgetItem(d.get("Notes", "")))

            # Hidden RideId in column 0's UserRole
            self.results.item(row, 0).setData(Qt.UserRole, d.get("RideId", ""))

    # ----- XP checker -----
    def _on_check_xp(self) -> None:
        try:
            reply = self.client.get_my_xp(passenger_email=self.user_email)
            balance = int(reply.get("BalanceXP", 0)) if isinstance(reply, dict) else 0
            self.xp_label.setText(f"XP: {balance}")
        except Exception as e:
            QMessageBox.warning(self, "XP", f"Could not fetch XP.\n{e}")

    # ----- Booking request -----
    def _on_request_clicked(self) -> None:
        ride_id = self._selected_ride_id()
        if not ride_id:
            QMessageBox.information(self, "No ride selected", "Please select a ride first.")
            return

        seats = int(self.seats.value())
        solo = 1 if self.solo.currentText().startswith("Yes") else 0
        pay_by = self.pay.currentText()

        try:
            reply = self.client.request_booking(
                ride_id=ride_id,
                passenger_email=self.user_email,
                requested_seats=seats,
                solo=solo,
                pay_by=pay_by
            )
        except Exception as e:
            QMessageBox.warning(self, "Booking failed", f"Could not contact server.\n{e}")
            return

        if isinstance(reply, dict) and reply.get("Ok"):
            QMessageBox.information(self, "Booking", reply.get("Message", "Booking requested ✔"))
        else:
            msg = reply.get("Message", "Please try again.") if isinstance(reply, dict) else "Please try again."
            QMessageBox.warning(self, "Booking failed", msg)

    # ----- Navigation placeholders -----
    def _on_back_clicked(self):
        # Later: replace with real navigation (e.g., self.hide(); self.parent_window.show())
        QMessageBox.information(self, "Back", "Returning to main page (placeholder).")

    def _on_history_clicked(self):
        # Later: open a history page; for now just a placeholder message
        QMessageBox.information(self, "History", "Opening booking history (placeholder).")
