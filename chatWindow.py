from PyQt5 import QtGui
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame, QSpacerItem, QGraphicsDropShadowEffect
from PyQt5.QtGui import QFont, QColor, QPixmap
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import peer_to_peer

class chatWindow(QWidget):

    def __init__(self, client, IPofR):

        super().__init__()

        self.layout=QVBoxLayout()
        self.frame_1=QFrame()
        self.frame_2=QFrame()
        
        self.layout_2=QHBoxLayout()
        self.frame_2.setLayout(layout_2)

        self.inputmessage=QLineEdit()
        self.inputmessage.setPlaceholderText("Enter message...")
        self.sendbutton=QPushButton("➤")
        self.sendbutton.setStyleSheet("""

            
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

        """)

        self.sendbutton.clicked.connect(lambda: on_send_button_click(self, inputmessage.text()))


    def on_send_button_click(self, text, client, IPofR):
        
        peer_to_peer.sendMessage(test, IPofR)



        
