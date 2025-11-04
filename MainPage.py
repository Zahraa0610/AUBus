from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import SignInPage
import RegisterPage
import MainClient
import AccountSetUpPage
#import Authentication
#import Registration
#import AccountSetUp

class MainPage(QWidget):

    def __init__(self):
        super().__init__()

        self.client=MainClient.Client()

        self.SignInWindow=SignInPage.SignInPage(self, self.client)
        self.RegisterWindow=RegisterPage.RegisterPage(self, self.client, )

        #sign in button
        self.SignInButton=QPushButton("Sign in")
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
        self.SignInButton.setGeometry(10, 10, 10, 10)
        self.SignInButton.clicked.connect(lambda: UI_buttons.onSignInClick(self, self.SignInWindow))


        #register button
        self.RegisterButton=QPushButton("Register")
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
                background-color: darkpink;
            }
            """
        )
        self.RegisterButton.setGeometry(10, 10, 10, 10)
        self.RegisterButton.clicked.connect(lambda: UI_buttons.onRegisterClick(self, self.RegisterWindow))


        #first label
        self.first_label=QLabel("WELCOME TO AUBUS")
        self.first_label.setAlignment(Qt.AlignCenter)
        self.first_label.setFont(QFont('Times New Roman', 40))
        self.first_label.move(500,10)

        #layout of the frame
        self.layout_wel_frame=QVBoxLayout() 
        self.WelcomeFrame=QFrame()
        self.WelcomeFrame.setStyleSheet(
                """

                    QFrame{
                        background-color:#fde9df;
                        border: 2px solid #555;
                        border-radius: 8px;
                        border-color: #fde9df
                    }
                """
        )
        self.WelcomeFrame.setLayout(self.layout_wel_frame)
        self.layout_wel_frame.addSpacing(150)
        self.layout_wel_frame.addWidget(self.first_label, alignment=Qt.AlignTop | Qt.AlignHCenter)
        self.layout_wel_frame.addSpacing(50)
        self.layout_wel_frame.addWidget(self.SignInButton,alignment=Qt.AlignVCenter)
        self.layout_wel_frame.addSpacing(-20)
        self.layout_wel_frame.addWidget(self.RegisterButton,alignment=Qt.AlignVCenter)


        #layout of the first page
        self.layout_first_page=QVBoxLayout() 
        self.layout_first_page.addWidget(self.WelcomeFrame)

        #first window
        self.setWindowTitle("Welcome!")
        self.setLayout(self.layout_first_page)
        self.setGeometry(500,600,600,800)
        self.show()

app=QApplication(sys.argv)
window=MainPage()
app.exec_()