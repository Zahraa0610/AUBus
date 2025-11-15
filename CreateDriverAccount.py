from PyQt5 import QtGui
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout,QHBoxLayout ,QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame, QSpacerItem, QGraphicsDropShadowEffect, QCheckBox
from PyQt5.QtGui import QFont, QColor, QPixmap
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import ScheduleEditting
import MainClient

class CreateDriverAccount(QWidget):

    def __init__(self, client, email):

        super().__init__()

        self.client=client
        self.email=email

        self.layout=QVBoxLayout()
        self.setLayout(self.layout)

        self.DriverFrameLayout=QVBoxLayout()


        self.label_am=QLabel("Write something about yourself!")
        
        self.entryboxaboutme=QLineEdit()
        self.entryboxaboutme.setFont(QFont('Courier',10))
        self.DriverFrameLayout=QVBoxLayout()
        
        self.scheduleditbutton=QPushButton("Schedule")
        self.scheduleditbutton.clicked.connect(self.onScheduleButtonClick)
        self.scheduleditbutton.setFixedSize(80,40)
        self.scheduleditbutton.setStyleSheet(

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

        #accept changes

        self.cb = QCheckBox("I would like to change my account to a driver account")
        self.cb.setFont(QFont("Bodoni 72 Smallcaps", 14))
        self.cb.stateChanged.connect(self.on_checkbox_state_changed)

        self.cb.setStyleSheet("""
            QCheckBox {
                spacing: 8px;
            }

            QCheckBox::indicator {
                width: 20px;
                height: 20px;
                border-radius: 4px;
                border: 2px solid #fd99b3;      /* pink border */
                background: white;
            }

            QCheckBox::indicator:hover {
                border-color: #ffb3c6;          /* lighter pink on hover */
            }

            QCheckBox::indicator:checked {
                background-color: #fd99b3;      /* pink fill when checked */
                border-color: #fd99b3;
            }
        """)

        self.DriverFrameLayout.addWidget(self.cb)

        #DONE BUTTON
        self.donebutton_2=QPushButton("DONE")
        self.donebutton_2.setStyleSheet(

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
        self.donebutton_2.clicked.connect(lambda: MainClient.Client.onNewDriverDoneButtonClick(self,self.client,self.email,self.entryboxaboutme.text()))



        self.DriverFrame=QFrame()
        self.DriverFrame.setLayout(self.DriverFrameLayout)
        self.DriverFrame.setStyleSheet("""

            QFrame{
            
                background-color:#fde9df;
                padding:10px;
            
            }
        
            """)
        

        self.DriverFrameLayout.addWidget(self.label_am)
        self.DriverFrameLayout.addWidget(self.entryboxaboutme)
        self.DriverFrameLayout.addWidget(self.scheduleditbutton)
        self.DriverFrameLayout.addWidget(self.donebutton_2)

        self.layout.addWidget(self.DriverFrame)
        self.DriverFrame.setLayout(self.DriverFrameLayout)

    def onScheduleButtonClick(self):
        self.ScheduleEditWindow=ScheduleEditting.Schedule(self.client,self.email)
        self.ScheduleEditWindow.show()

    def on_checkbox_state_changed(self, state):
        if self.cb.isChecked():
            print("Checkbox is now CHECKED")
            self.client.change_to_driver(self.email)
