from PyQt5 import QtGui
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout,QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame, QSpacerItem, QGraphicsDropShadowEffect, QScrollArea
from PyQt5.QtGui import QFont, QColor, QPixmap
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import p2p_chat

class chatWindow(QWidget):

    def __init__(self, client, emailofR):

        super().__init__()

        self.p2p=p2p_node
        self.my_email=my_email
        self.peer_email=peer_email
        self.ride_id=ride_id

        self.textwidget=QLabel(" ")
        self.last_reply=" "

        self.layout=QVBoxLayout()
        self.frame_1=QFrame()
        self.frame_2=QFrame()
        
        self.layout_2=QHBoxLayout()
        self.layout_1=QVBoxLayout()
        self.frame_2.setLayout(self.layout_2)
        self.frame_1.setLayout(self.layout_1)

        self.scroll_area=QScrollArea()
        self.scroll_area.setWidget(self.frame_1)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)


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
        self.layout_2.addWidget(self.inputmessage)
        self.layout_2.addWidget(self.sendbutton)

        self.sendbutton.clicked.connect(lambda: self.on_send_button_click(self.inputmessage.text(),client,9000))

        self.layout.addWidget(self.scroll_area)
        self.layout.addWidget(self.frame_2)

        self.setLayout(self.layout)



    def on_send_button_click(self, text, client, emailofR):
        self.pushUpChatBubble(text, "sending")
        self.p2p.send_message(text, emailofR, self.textwidget)
        self.input_line.clear()


    def on_message_recieve(self, text):
        if self.textwidget.text()!=self.last_reply:
            text=self.textwidget.text()
            last_reply=text
        self.pushUpChatBubble(text, "recieve")



    def pushUpChatBubble(self, text, type_):
        message_frame = QFrame()

        if type_=="sending":
            message_frame.setStyleSheet("""
                QFrame {
                    background-color: #fd99b3;
                    border-radius: 15px;
                }
            """)

        else: 
            message_frame.setStyleSheet("""
                QFrame {
                    background-color: #fdaac0;
                    border-radius: 15px;
                }
            """)

        message_layout = QVBoxLayout(message_frame)
        message_itself = QLabel(text)
        message_itself.setWordWrap(True) 

        message_layout.addWidget(message_itself)
        self.layout_1.addWidget(message_frame)

        bar=self.scroll_area.verticalScrollBar()
        bar.setValue(bar.maximum())


            
