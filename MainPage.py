from PyQt5 import QtGui
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame, QSpacerItem, QGraphicsDropShadowEffect
from PyQt5.QtGui import QFont, QColor, QPixmap
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import SignInPage
import RegisterPage
import MainClient
import AccountSetUpPage

class MainPage(QWidget):

    def __init__(self):
        super().__init__()

        self.client=MainClient.Client()

        self.SignInWindow=SignInPage.SignInPage(self, self.client)
        self.RegisterWindow=RegisterPage.RegisterPage(self, self.client)

        #sign in button
        self.SignInButton=QPushButton("sign in")
        self.SignInButton.setStyleSheet(
            """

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
            """
        )
        self.SignInButton.setFixedSize(500, 50)
        self.SignInButton.clicked.connect(lambda: UI_buttons.onSignInClick(self, self.SignInWindow))
        self.SignInButton.setFont(QFont('Bodoni 72 Smallcaps',20))


        #register button
        self.RegisterButton=QPushButton("register")
        self.RegisterButton.setStyleSheet(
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
        self.RegisterButton.clicked.connect(lambda: UI_buttons.onRegisterClick(self, self.RegisterWindow))
        self.RegisterButton.setFixedSize(500, 50)
        self.RegisterButton.setFont(QFont('Bodoni 72 Smallcaps',20))

        #first label
        self.first_label=QLabel("Welcome to")
        self.first_label.setAlignment(Qt.AlignCenter)
        self.first_label.setFont(QFont('Savoye LET', 50))


        self.first_label_2=QLabel("AUBUS")
        self.first_label_2.move(500,10)
        self.first_label_2.setFont(QFont('Academy Engraved LET', 80))

        

        #layout of the frame
        self.layout_wel_frame=QVBoxLayout() 
        self.WelcomeFrame=QFrame()
        self.WelcomeFrame.setStyleSheet(
                """

                    QFrame{
                        background-color: #fde9df;
                        border: 2px solid #555;
                        border-radius: 8px;
                        border-color: #fde9df
                    }
                """
        )
        

        self.layout_wel_frame.addSpacing(50)
        self.WelcomeFrame.setLayout(self.layout_wel_frame)
        self.label_container = QWidget()
        self.label_layout = QVBoxLayout(self.label_container)
        self.label_layout.setSpacing(2)
        self.label_layout.addStretch(5)
        self.label_layout.setContentsMargins(0, 0, 0, 0)
        self.label_layout.addWidget(self.first_label, alignment=Qt.AlignHCenter)
        self.label_layout.addSpacing(2)
        self.label_layout.addWidget(self.first_label_2, alignment=Qt.AlignHCenter)
        self.layout_wel_frame.addWidget(self.label_container)

        #self.layout_wel_frame.addSpacing(50)
<<<<<<< HEAD
        # Create a QLabel
        label = QLabel(self)

        # Load and set image
=======
        label = QLabel(self)

>>>>>>> 0dbe09a87c4a9bcb401c33bdf99139d5f9afc74e
        pixmap = QPixmap("logo.png")
        pixmap = pixmap.scaled(300, 500, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        label.setPixmap(pixmap)

<<<<<<< HEAD
        # Optional: resize label to fit the image
=======
>>>>>>> 0dbe09a87c4a9bcb401c33bdf99139d5f9afc74e
        label.setScaledContents(True)
        self.layout_wel_frame.addWidget(label, alignment=Qt.AlignCenter)
        self.layout_wel_frame.setStretch(0, 1)   # space above
        self.layout_wel_frame.setStretch(2, 1)

        self.button_container = QWidget()
        self.button_layout = QVBoxLayout()
        self.button_layout.setContentsMargins(0, 0, 0, 0)
        self.button_layout.setSpacing(20)  # tiny gap between buttons
        self.button_layout.addWidget(self.SignInButton)
        self.button_layout.addWidget(self.RegisterButton)
        self.button_container.setLayout(self.button_layout)
        self.layout_wel_frame.addWidget(self.button_container, alignment=Qt.AlignHCenter)
        self.layout_wel_frame.addSpacing(100)

        #layout of the first page
        self.layout_first_page=QVBoxLayout() 
        self.layout_first_page.addWidget(self.WelcomeFrame)
        self.layout_first_page.setSpacing(2)

        #first window
        self.setWindowTitle("Welcome!")
        self.setLayout(self.layout_first_page)
        self.setGeometry(500,600,600,800)
        self.show()

app=QApplication(sys.argv)
window=MainPage()
app.exec_()