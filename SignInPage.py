from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons


class SignInPage(QWidget):


    def __init__(self, window, client):

        super().__init__()

        #WIDGETS ON SIGN IN PAGE

        #LABELS AND ENTRY BOXES
        self.label_si_1=QLabel("AUB email: ")
        self.label_si_1.setFont(QFont("Courier"))
        self.entryboxemail_1=QLineEdit()

        self.label_si_2=QLabel("Password: ")
        self.label_si_2.setFont(QFont("Courier"))
        self.entryboxpassword_1=QLineEdit()

        self.label_si_4=QLabel(" ")
        self.label_si_4.setFont(QFont("Courier"))

        #SIGN IN BUTTON
        self.signinbutton=QPushButton("SIGN IN")

        print("DEBUG: SignInPage created")
        self.signinbutton.clicked.connect(lambda: client.onsigninbuttonclick(self.entryboxemail_1.text(),
                                                                             self.entryboxpassword_1.text(),
                                                                             self.label_si_4,
                                                                             self))
        self.signinbutton.setStyleSheet(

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

        #GOBACKBUTTON

        self.gobackbutton_si=QPushButton("<")
        self.gobackbutton_si.clicked.connect(lambda: UI_buttons.onClickGBB(self, window))
        self.gobackbutton_si.setMaximumSize(40, 40)
        self.gobackbutton_si.setStyleSheet(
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



        #SIGN IN FRAME LAYOUT
        self.layout_si_frame=QVBoxLayout()

        #ADDING WIDGETS TO FRAME LAYOUT
        self.layout_si_frame.addWidget(self.gobackbutton_si)
        self.layout_si_frame.addWidget(self.label_si_1)
        self.layout_si_frame.addSpacing(2)
        self.layout_si_frame.addWidget(self.entryboxemail_1)
        self.layout_si_frame.addSpacing(10)
        self.layout_si_frame.addWidget(self.label_si_2)
        self.layout_si_frame.addSpacing(2)
        self.layout_si_frame.addWidget(self.entryboxpassword_1)
        self.layout_si_frame.addSpacing(50)
        self.layout_si_frame.addWidget(self.signinbutton)
        self.layout_si_frame.addSpacing(10)
        self.layout_si_frame.addWidget(self.label_si_4)

        #SIGN IN FRAME
        self.SignInFrame=QFrame()
        self.SignInFrame.setLayout(self.layout_si_frame)
        self.SignInFrame.setStyleSheet(
            """

            QFrame{

                background-color:#fde9df;
                padding:10px;


            }

            """
        )


        #SIGN IN LAYOUT
        self.layout_sign_in=QVBoxLayout()
        self.layout_sign_in.addWidget(self.SignInFrame)

        #SIGN IN WINDOW
        self.setWindowTitle("Sign in")
        self.setGeometry(500,600,600,800)
        self.setLayout(self.layout_sign_in)

