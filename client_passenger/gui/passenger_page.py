# client_passenger/ui/passenger_page.py
from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout

class PassengerPage(QWidget):
    def __init__(self, client=None, session=None, parent=None):
        super().__init__(parent)
        self.client = client
        self.session = session

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Passenger Page Placeholder"))
        self.setLayout(layout)
        self.setWindowTitle("Passenger - AUBus")
