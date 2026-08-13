from PyQt5 import QtGui
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout,QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame, QSpacerItem, QGraphicsDropShadowEffect, QScrollArea
from PyQt5.QtGui import QFont, QColor, QPixmap
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import p2p_chat
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class ratingWindow(QWidget):

    def __init__(self, client, email_client, email_peer):

        super().__init__()

        self.email_client=email_client
        self.email_peer=email_peer
        self.client=client
        self.label=QLabel(f"How was your ride?")
        self.layout=QVBoxLayout()
        self.frame=QFrame()
        self.frame.setStyleSheet("""QFrame{
            
                background-color: #fde9df;
                border: 2px solid #555;
                border-radius: 8px;
                border-color: #fde9df
            
            }
        """)

        self.rating_combo=QComboBox()
        self.rating_combo.addItems([
        "⭐ 1.0",
        "⭐⭐ 2.0",
        "⭐⭐⭐ 3.0",
        "⭐⭐⭐⭐ 4.0",
        "⭐⭐⭐⭐⭐ 5.0"
        ])

        self.rating_combo.setCurrentIndex(-1)  # start empty (no rating selected)
        self.rating_combo.currentIndexChanged.connect(self.on_rating_changed)
        self.rating_combo.setStyleSheet("""
            QComboBox {
                background-color: #fde9df;     
                border: 2px solid #fdaac0;    
                border-radius: 16px;
                padding: 4px 28px 4px 10px;  
                color: #3a252b;               
                font: 13px "Times New Roman";
            }

            QComboBox:hover {
                background-color: #ffd5e1;
            }

            QComboBox:focus {
                border: 2px solid #fd99b3;
            }


            QComboBox::drop-down {
                border: none;
                width: 22px;
                padding-right: 4px;
            }


            QComboBox::down-arrow {
                image: none;
                width: 0;
                height: 0;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 7px solid #3a252b;  
                margin-right: 3px;
            }

   
            QComboBox QAbstractItemView {
                background-color: #fde9df;
                border: 1px solid #fdaac0;
                selection-background-color: #fdaac0;
                selection-color: #3a252b;
                outline: 0;
            }
        """)


        self.layout.addWidget(self.label)
        self.layout.addWidget(self.rating_combo)

        self.setLayout(self.layout)


    def on_rating_changed(self, index):

        selected=self.rating_combo.currentText()

        self.client.rating(self.email_client, self.email_peer, selected)



