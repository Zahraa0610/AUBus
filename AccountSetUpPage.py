from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import MainClient

class AccountSetUpPage(QWidget):

    def __init__(self, email):

        super().__init__()
        
        self.label_a_1=QLabel()
        self.label_a_1.setText("Welcome to AUBUS. Fill out the information below: ")
        self.label_a_1.setFont(QFont("Apple Chancery", 40))

        self.label_a_name=QLabel("Enter your first name: ")
        self.entryboxname=QLineEdit()

        self.label_b_name=QLabel("Enter your last name: ")
        self.entryboxlastname=QLineEdit()

        self.label_area=QLabel("In which area do you live?")
        self.area_drop_down=QComboBox()
        self.area_drop_down.addItems(["Beirut", "Tropoli", "Mount Lebanon", "Saida", "Sour", "Zahle", "Jounieh", "Nabatieh", "Batroun"])

        self.label_driver=QLabel("Can you serve as a driver?")
        self.driver_yes_or_no=QComboBox()

        # Add items to the dropdown
        self.driver_yes_or_no.addItem("No :()")
        self.driver_yes_or_no.addItem("Yes!")
        self.driver_yes_or_no.currentIndexChanged.connect(self.selection_made)


        #FIRST TIME SET UP ACCOUNT FRAME LAYOUT
        self.FTFLayout=QVBoxLayout()
        self.FTFLayout.addWidget(self.label_a_1)

        #DONE BUTTON
        self.donebutton=QPushButton("DONE")
        self.donebutton.clicked.connect(lambda: MainClient.onDoneButtonClick(self,email,entryboxname.text(),entryboxlastname.text()))

        #ADDING WIDGETS TO ACCOUNT FRAME LAYOUT
        self.FTFLayout.addWidget(self.label_a_1)
        self.FTFLayout.addWidget(self.label_a_name)
        self.FTFLayout.addWidget(self.entryboxname)
        self.FTFLayout.addWidget(self.label_b_name)
        self.FTFLayout.addWidget(self.entryboxlastname)
        self.FTFLayout.addWidget(self.label_driver)
        self.FTFLayout.addWidget(self.driver_yes_or_no)
        self.FTFLayout.addWidget(self.label_area)
        self.FTFLayout.addWidget(self.area_drop_down)
        self.FTFLayout.addWidget(self.donebutton)


        #FIRST TIME SET UP ACCOUNT FRAME
        self.FirstTimeFrame=QFrame()
        self.FirstTimeFrame.setLayout(self.FTFLayout)
        self.FirstTimeFrame.setStyleSheet( """

            QFrame{

                background-color:#fde9df;
                padding:10px;


            }

            """)

        """
        #enable scrolling
        scroll=QScrollArea()
        scroll.setWidgetResizable(True) 
        scroll_layout=QVBoxLayout()
        """

        
        #DRIVER SPECIFIC QUESTIONS

        self.DriverFrameLayout=QVBoxLayout()
        self.label_d1=QLabel("Fill out the following according to your commuting times to and from AUB:")
        self.mondaycombo=QComboBox()
        self.mondaycombo.addItems(["7:00AM --> 8:00AM", "8:00AM --> 9:00AM", "9:00AM --> 10AM", "10AM --> 11AM", "11AM --> 12PM", "12PM --> 1PM" ,"1PM --> 2PM",
"2PM --> 3PM","3PM --> 4PM", "4PM --> 5PM", "5PM --> 6PM","6PM --> 7PM"])
        self.tuesdaycombo=QComboBox()
        self.tuesdaycombo.addItems(["7:00AM --> 8:00AM", "8:00AM --> 9:00AM", "9:00AM --> 10AM", "10AM --> 11AM", "11AM --> 12PM", "12PM --> 1PM" ,"1PM --> 2PM",
"2PM --> 3PM","3PM --> 4PM", "4PM --> 5PM", "5PM --> 6PM","6PM --> 7PM"])
        self.wednesdaycombo=QComboBox()
        self.wednesdaycombo.addItems(["7:00AM --> 8:00AM", "8:00AM --> 9:00AM", "9:00AM --> 10AM", "10AM --> 11AM", "11AM --> 12PM", "12PM --> 1PM" ,"1PM --> 2PM",
"2PM --> 3PM","3PM --> 4PM", "4PM --> 5PM", "5PM --> 6PM","6PM --> 7PM"])
        self.thursdaycombo=QComboBox()
        self.thursdaycombo.addItems(["7:00AM --> 8:00AM", "8:00AM --> 9:00AM", "9:00AM --> 10AM", "10AM --> 11AM", "11AM --> 12PM", "12PM --> 1PM" ,"1PM --> 2PM",
"2PM --> 3PM","3PM --> 4PM", "4PM --> 5PM", "5PM --> 6PM","6PM --> 7PM"])
        self.fridaycombo=QComboBox()
        self.fridaycombo.addItems(["7:00AM --> 8:00AM", "8:00AM --> 9:00AM", "9:00AM --> 10AM", "10AM --> 11AM", "11AM --> 12PM", "12PM --> 1PM" ,"1PM --> 2PM",
"2PM --> 3PM","3PM --> 4PM", "4PM --> 5PM", "5PM --> 6PM","6PM --> 7PM"])

        self.DriverFrameLayout.addWidget(self.label_d1)
        self.DriverFrameLayout.addWidget(self.mondaycombo)
        self.DriverFrameLayout.addWidget(self.tuesdaycombo)
        self.DriverFrameLayout.addWidget(self.wednesdaycombo)
        self.DriverFrameLayout.addWidget(self.thursdaycombo)
        self.DriverFrameLayout.addWidget(self.fridaycombo)
        self.DriverFrame=QFrame()
        self.DriverFrame.setLayout(self.DriverFrameLayout)
        
        #FIRST TIME LAYOUT
        self.FirstTimeLayout=QVBoxLayout()
        self.FirstTimeLayout.addWidget(self.FirstTimeFrame)
        self.FirstTimeLayout.addWidget(self.DriverFrame)
        self.DriverFrame.hide()
        self.setLayout(self.FirstTimeLayout)


        #FIRST TIME LOG IN WINDOW
        self.setWindowTitle("Welcome!")
        self.setGeometry(500,600,600,800)


    def selection_made(self, index):
        selected=self.driver_yes_or_no.currentText()

        if selected=="Yes!":
            self.DriverFrame.show()
        
        else:
            self.DriverFrame.hide()







