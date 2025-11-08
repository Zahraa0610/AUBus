from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import SignInPage
import AccountSetUpPage
#import Authentication
#import Registration
#import AccountSetUp

class RegisterPage(QWidget):

    def __init__(self, window, client):

        super().__init__()

        self.client=client

        #GOBACKBUTTON

        self.gobackbutton_r=QPushButton("<")
        self.gobackbutton_r.clicked.connect(lambda: UI_buttons.onClickGBB(self, window))
        self.gobackbutton_r.setMaximumSize(40, 40)
        self.gobackbutton_r.setStyleSheet(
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

        #ENTRY BOXES AND THEIR LABELS
        self.label_r_1=QLabel("Please enter your AUB email: ")
        self.label_r_1.setFont(QFont("Courier"))
        self.entryboxemail_2=QLineEdit()

        self.label_r_2=QLabel("Set password: ")
        self.label_r_2.setFont(QFont("Courier"))
        self.entryboxpassword_2=QLineEdit()

        self.label_r_3=QLabel("Confirm password: ")
        self.label_r_3.setFont(QFont("Courier"))
        self.entryboxconfirm=QLineEdit()

        self.label_r_4=QLabel("...")
        self.label_r_4.setFont(QFont("Courier"))

        self.setUpWindow=AccountSetUpPage.AccountSetUpPage(self.client,self.entryboxemail_2)

        #LAYOUT OF REGISTER FRAME
        self.layout_reg_frame=QVBoxLayout()

        #REGISTER FRAME
        self.RegisterFrame=QFrame() 
        self.RegisterFrame.setLayout(self.layout_reg_frame)
        self.RegisterFrame.setStyleSheet(
            """

            QFrame{

                background-color:#fde9df;
                padding:10px;


            }

            """
        )

        #REGISTER BUTTON


        self.registerbutton=QPushButton("REGISTER")
        self.registerbutton.setStyleSheet(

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
        self.registerbutton.clicked.connect(lambda: client.onregisterbuttonclick(self.entryboxpassword_2.text(), self.entryboxconfirm.text(), self.entryboxemail_2.text(), self.label_r_4, self, self.setUpWindow))


        #ADDING WIDGETS TO REGISTER FRAME
        self.layout_reg_frame.addWidget(self.gobackbutton_r)
        self.layout_reg_frame.addWidget(self.label_r_1)
        self.layout_reg_frame.addWidget(self.entryboxemail_2)
        self.layout_reg_frame.addSpacing(10)
        self.layout_reg_frame.addWidget(self.label_r_2)
        self.layout_reg_frame.addWidget(self.entryboxpassword_2)
        self.layout_reg_frame.addSpacing(10)
        self.layout_reg_frame.addWidget(self.label_r_3)
        self.layout_reg_frame.addWidget(self.entryboxconfirm)
        self.layout_reg_frame.addSpacing(10)
        self.layout_reg_frame.addWidget(self.registerbutton)
        self.layout_reg_frame.addWidget(self.label_r_4)


        #REGISTER LAYOUT
        self.layout_register=QVBoxLayout() 
        self.layout_register.addWidget(self.RegisterFrame)



        #REGISTER WINDOW
        self.setWindowTitle("Register")
        self.setGeometry(500,600,600,800)
        self.setLayout(self.layout_register)


