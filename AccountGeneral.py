from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame
from PyQt5.QtGui import QFont, QColor, QPixmap
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import displayDriverProfile
from client_passenger.gui.passenger_page import PassengerPage
from client_passenger.net.passenger_client import PassengerClient
from chatWindow import chatWindow
from p2p_chat import P2PChatNode
import MainClient
import CreateDriverAccount

class AccountGeneral(QWidget):

    def __init__(self, client, email):

        super().__init__()

        self.client=client
        self.email=email
        self.passenger_email=None

        self.passenger_page=None

        self.frame=QFrame()
        self.frame.setStyleSheet("""

            QFrame{

                background-color:#fadad9;
                padding:10px;


            }

        """)
        
        self.layout=QVBoxLayout()
        self.layout.addWidget(self.frame)

        self.frame_layout=QVBoxLayout()

        #THIS PART IS TEMPORARY AND WILL BE MOVED TO THE INDIVIDUAL DRIVER/PASSENGER SIDES!!!!

        self.chatbutton=QPushButton("chat")
        self.chatbutton.clicked.connect(lambda: self.chatbuttonclicked())

        self.frame_layout.addWidget(self.chatbutton)
        self.label=QLabel(f"Welcome back, {self.client.request_first_name(email).decode('utf-8')}!")
        self.label.setFont(QFont('Apple Chancery', 50))

        self.driver_button=QPushButton("DRIVER")
        self.driver_button.setStyleSheet(
            """

            QPushButton {
                background-color: lightpink;
                color: black;
            }
            QPushButton:hover {
                background-color: pink;
                color: white;
            }
            QPushButton:pressed {
                background-color: pink;
            }
            """
        )
        self.driver_button.clicked.connect(lambda: self.on_driver_button_click(self.client, email))

        self.passenger_button=QPushButton("PASSENGER")
        self.passenger_button.setStyleSheet(
            """

            QPushButton {
                background-color: lightpink;
                color: black;
            }
            QPushButton:hover {
                background-color: pink;
                color: white;
            }
            QPushButton:pressed {
                background-color: pink;
            }
            """
        )
        self.passenger_button.clicked.connect(lambda: self.on_passenger_button_click(email))

        self.frame.setLayout(self.frame_layout)

        label2 = QLabel(self)

        pixmap = QPixmap("logo.png")
        pixmap = pixmap.scaled(300, 500, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        label2.setPixmap(pixmap)

        label2.setScaledContents(True)
        self.frame_layout.addWidget(label2, alignment=Qt.AlignCenter)
        self.frame_layout.setStretch(0, 1)   
        self.frame_layout.setStretch(2, 1)

        self.frame_layout.addWidget(self.label)
        self.frame_layout.addWidget(self.passenger_button)
        self.frame_layout.addWidget(self.driver_button)

        self.setWindowTitle("Hello again!")
        self.setGeometry(500,600,600,800)
        self.setLayout(self.layout)
    
    

    def on_passenger_button_click(self, email):
        first = self.client.request_first_name(email).decode('utf-8')
        last = self.client.request_last_name(email).decode('utf-8')
        full_name = f"{first} {last}"
        xp_balance = 0  # still fake

        # get rating from server
        rating_bytes = self.client.request_rating(email)
        try:
            rating_str = rating_bytes.decode('utf-8')
            passenger_rating = float(rating_str)
        except Exception:
            passenger_rating = 0.0

        self.passenger_client = PassengerClient(host="localhost", port=5008)
        self.passenger_client.connect()

        self.passenger_page = PassengerPage(
            client=self.passenger_client,
            passenger_email=email,
            parent=self,
            display_name=full_name,
            xp_balance=xp_balance,
            passenger_rating=passenger_rating,
        )
        self.passenger_page.show()
        self.hide()


    def on_driver_button_click(self, client ,email):
        if client.request_is_driver(email)==True:
            print("Email when you click driver button: ", email)
            self.driverprofile=displayDriverProfile.DisplayDriverProfile(self, self.client, email)
            self.driverprofile.show()
            self.hide()
        else:
            DriverCreateWindow=CreateDriverAccount.CreateDriverAccount(client, email)
            DriverCreateWindow.show()

    def chatbuttonclicked(self):
        """
        TEMPORARY driver-side chat button.

        Later you can move this logic to your real driver window and
        replace the dummy passenger_email / ride_id with real booking data.
        """
        # 1) Start P2P listener on a fixed port (driver side)
        if not hasattr(self, "p2p_node") or self.p2p_node is None:
            self.p2p_node = P2PChatNode(listen_port=6002)
            self.p2p_node.start_listener()
            print("Driver P2P listener started on port 6002")

        # 2) TEMP: fake passenger email + ride_id for now
        #    → later, when this code is in the real driver page,
        #      you will get these from the chosen booking.
        booking=self.client.request_current_booking_info(self.email)
        passenger_email=booking.get("passenger_email")
        ride_id =  booking.get("ride_id")                

        # 3) Open the chat window bound to this node
        self.chat_window = chatWindow(
            p2p_node=self.p2p_node,
            my_email=self.email,          # driver email (current user)
            peer_email=passenger_email,   # passenger email (placeholder)
            ride_id=ride_id,
        )
        self.chat_window.show()



"""
    def chatbuttonclicked(self):
        if not self._last_confirmed_booking_id:
            print("No confirmed booking to chat about.")
            return

        booking = self._current_bookings.get(self._last_confirmed_booking_id)
        if not booking:
            print("Booking not found for chat.")
            return

        # adjust key name if needed based on your server response
        driver_email = booking.get("driver_email")
        if not driver_email:
            print("No driver_email in booking; cannot open chat.")
            return

        if self.client is None or self.passenger_email is None:
            print("Missing client or passenger email for chat.")
            return

        # ---- P2P node for this chat ----
        # You should already have some P2P node in your architecture.
        # Example: if you store it on the client as self.client.p2p_node:
        p2p_node = getattr(self.client, "p2p_node", None)
        if p2p_node is None:
            print("No p2p_node found on client; cannot start chat.")
            return

        # keep reference so it doesn't get garbage-collected
        self.chat_window = ChatWindow(
            p2p_node=p2p_node,
            my_email=self.passenger_email,
            peer_email=driver_email,
            ride_id=self._last_confirmed_booking_id,
            parent=self
        )
        self.chat_window.show()

        
"""


