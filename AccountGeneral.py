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

import MainClient
import CreateDriverAccount

class AccountGeneral(QWidget):

    def __init__(self, client, email):

        super().__init__()

        self.client=client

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
        self.chatbutton.clicked.connect(lambda: self.chatbuttonclicked(client, 9000))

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


    def chatbuttonclicked(self, client, IPR):
        import chatWindow
        self.chatWindow=chatWindow.chatWindow(client, IPR)
        self.chatWindow.show()

        





