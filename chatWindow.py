from PyQt5 import QtGui
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout,QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame, QSpacerItem, QGraphicsDropShadowEffect, QScrollArea
from PyQt5.QtGui import QFont, QColor, QPixmap
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import p2p_chat

# chat_window.py
from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QLineEdit,
    QPushButton, QFrame, QScrollArea
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class chatWindow(QWidget):

    def __init__(self, p2p_node, my_email, peer_email, ride_id):
        super().__init__()

        self.p2p = p2p_node
        self.my_email = my_email
        self.peer_email = peer_email
        self.ride_id = ride_id

        self.p2p.chat_window = self

        self.setWindowTitle(f"Chat with {self.peer_email}")
        self.resize(400, 500)

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.frame_1 = QFrame()
        self.frame_1.setStyleSheet("""

            QFrame{
            
                background-color: #fde9df;
                border: 2px solid #555;
                border-radius: 8px;
                border-color: #fde9df
            
            
            }


        """)
        self.layout_1 = QVBoxLayout(self.frame_1)
        self.layout_1.setSpacing(8)
        self.layout_1.addStretch()  

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidget(self.frame_1)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        self.frame_2 = QFrame()
        self.layout_2 = QHBoxLayout(self.frame_2)

        self.inputmessage = QLineEdit()
        self.inputmessage.setPlaceholderText("Enter message...")

        self.sendbutton = QPushButton("➤")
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

        self.sendbutton.clicked.connect(self.on_send_button_click)

        self.layout.addWidget(self.scroll_area)
        self.layout.addWidget(self.frame_2)

    def on_send_button_click(self):
        text = self.inputmessage.text().strip()
        if not text:
            return

        # show outgoing bubble
        self.pushUpChatBubble(text, "sending")

        # send to peer via P2P
        self.p2p.send_message(text)

        # clear input
        self.inputmessage.clear()

    # -------------------- RECEIVE --------------------
    def on_message_receive(self, text: str):
        # called from P2PChatNode._recv_loop
        self.pushUpChatBubble(text, "receive")

    # -------------------- UI BUBBLE --------------------
    def pushUpChatBubble(self, text, type_):
        message_frame = QFrame()

        if type_ == "sending":
            message_frame.setStyleSheet("""
                QFrame {
                    background-color: #fd99b3;
                    border-radius: 15px;
                    padding: 8px;
                }
            """)
            align_right = True
        else:
            message_frame.setStyleSheet("""
                QFrame {
                    background-color: #fdaac0;
                    border-radius: 15px;
                    padding: 8px;
                }
            """)
            align_right = False

        message_layout = QVBoxLayout(message_frame)
        message_itself = QLabel(text)
        message_itself.setWordWrap(True)
        message_itself.setFont(QFont("Arial", 11))
        message_layout.addWidget(message_itself)

        # wrap in a horizontal layout to align left/right
        line = QHBoxLayout()
        if align_right:
            line.addStretch()
            line.addWidget(message_frame)
        else:
            line.addWidget(message_frame)
            line.addStretch()

        line_widget = QFrame()
        line_widget.setLayout(line)

        # insert above the stretch at the end
        self.layout_1.insertWidget(self.layout_1.count() - 1, line_widget)

        # auto-scroll to bottom
        bar = self.scroll_area.verticalScrollBar()
        bar.setValue(bar.maximum())



            
