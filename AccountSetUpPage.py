from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import MainClient
import ScheduleEditting

class AccountSetUpPage(QWidget):

    def __init__(self, client, email):

        super().__init__()
        
        self.email=email
        self.client=client

        self.ScheduleEditWindow=ScheduleEditting.Schedule(self.email)


        #BEGINNING
        self.label_a_1=QLabel()
        self.label_a_1.setText("Welcome to AUBUS. Fill out the information below: ")
        self.label_a_1.setFont(QFont("Apple Chancery", 40))

        self.label_driver=QLabel("Can you serve as a driver?")
        self.driver_yes_or_no=QComboBox()
        self.driver_yes_or_no.addItem("No :(")
        self.driver_yes_or_no.addItem("Yes!")
        self.driver_yes_or_no.currentIndexChanged.connect(self.selection_made)

        self.FTFLayout=QVBoxLayout()
        self.FTFLayout.addWidget(self.label_a_1)
        self.FTFLayout.addWidget(self.label_driver)
        self.FTFLayout.addWidget(self.driver_yes_or_no)

        self.FirstTimeFrame=QFrame()
        self.FirstTimeFrame.setLayout(self.FTFLayout)
        self.FirstTimeFrame.setStyleSheet( """

            QFrame{

                background-color:#fde9df;
                padding:10px;

            }

            """)








        #PASSENGER ONLY
        self.label_a_name=QLabel("Enter your first name: ")
        self.entryboxname=QLineEdit()

        self.label_b_name=QLabel("Enter your last name: ")
        self.entryboxlastname=QLineEdit()

        self.label_area=QLabel("In which area do you live?")
        self.area_drop_down=QComboBox()
        self.area_drop_down.addItems(["Beirut", "Tropoli", "Mount Lebanon", "Saida", "Sour", "Zahle", "Jounieh", "Nabatieh", "Batroun"])

        self.passengerlayout=QVBoxLayout()
        self.PassengerFrame=QFrame()
        self.PassengerFrame.setLayout(self.passengerlayout)
        self.PassengerFrame.setStyleSheet("""

            QFrame{
            
                background-color:#fde9df;
                padding:10px;
            
            }
        
            """)

        #DONE BUTTON
        self.donebutton_1=QPushButton("DONE")
        self.donebutton_1.clicked.connect(lambda: MainClient.onPassengerDoneButtonClick(self,email,entryboxname.text(),entryboxlastname.text(),))


        #ADDING WIDGETS TO FRAME LAYOUT
        self.passengerlayout.addWidget(self.label_a_name)
        self.passengerlayout.addWidget(self.entryboxname)
        self.passengerlayout.addWidget(self.label_b_name)
        self.passengerlayout.addWidget(self.entryboxlastname)
        self.passengerlayout.addWidget(self.label_area)
        self.passengerlayout.addWidget(self.area_drop_down)
        self.passengerlayout.addWidget(self.donebutton_1)


        """
        #enable scrolling
        scroll=QScrollArea()
        scroll.setWidgetResizable(True) 
        scroll_layout=QVBoxLayout()
        """

        
        #CAN BE A DRIVER

        self.label_a_name_2=QLabel("Enter your first name: ")
        self.entryboxname_2=QLineEdit()

        self.label_b_name_2=QLabel("Enter your last name: ")
        self.entryboxlastname_2=QLineEdit()

        self.label_area_2=QLabel("In which area do you live?")
        self.area_drop_down_2=QComboBox()
        self.area_drop_down_2.addItems(["Beirut", "Tropoli", "Mount Lebanon", "Saida", "Sour", "Zahle", "Jounieh", "Nabatieh", "Batroun"])

        self.label_am=QLabel("Write something about yourself!")
        self.entryboxaboutme=QLineEdit()

        self.DriverFrameLayout=QVBoxLayout()
        
        self.scheduleditbutton=QPushButton()
        self.scheduleditbutton.clicked.connect(self.onScheduleButtonClick)

        #DONE BUTTON
        self.donebutton_2=QPushButton("DONE")
        self.donebutton_2.clicked.connect(lambda: MainClient.Client.onDriverDoneButtonClick(self.client,email,self.entryboxname.text(),self.entryboxlastname.text(), self.area_drop_down_2.currentText(), self.entryboxaboutme.text()))


       
        self.DriverFrame=QFrame()
        self.DriverFrame.setLayout(self.DriverFrameLayout)
        self.DriverFrame.setStyleSheet("""

            QFrame{
            
                background-color:#fde9df;
                padding:10px;
            
            }
        
            """)
        
        self.DriverFrameLayout.addWidget(self.label_a_name_2)
        self.DriverFrameLayout.addWidget(self.entryboxname_2)
        self.DriverFrameLayout.addWidget(self.label_b_name_2)
        self.DriverFrameLayout.addWidget(self.entryboxlastname_2)
        self.DriverFrameLayout.addWidget(self.label_area_2)
        self.DriverFrameLayout.addWidget(self.area_drop_down_2)
        self.DriverFrameLayout.addWidget(self.label_am)
        self.DriverFrameLayout.addWidget(self.entryboxaboutme)
        self.DriverFrameLayout.addWidget(self.scheduleditbutton)
        self.DriverFrameLayout.addWidget(self.donebutton_2)

        #FIRST TIME LAYOUT
        self.FirstTimeLayout=QVBoxLayout()
        self.FirstTimeLayout.addWidget(self.FirstTimeFrame)
        self.FirstTimeLayout.addWidget(self.DriverFrame)
        self.FirstTimeLayout.addWidget(self.PassengerFrame)
        self.DriverFrame.hide()
        self.PassengerFrame.hide()
        self.setLayout(self.FirstTimeLayout)



        #FIRST TIME LOG IN WINDOW
        self.setWindowTitle("Welcome!")
        self.setGeometry(500,600,600,800)


    def selection_made(self, index):
        selected=self.driver_yes_or_no.currentText()

        if selected=="Yes!":
            self.DriverFrame.show()
            self.PassengerFrame.hide()
        
        else:
            self.PassengerFrame.show()
            self.DriverFrame.hide()

    def onScheduleButtonClick(self):
        self.ScheduleEditWindow.show()












