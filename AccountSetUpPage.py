from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame,QSizePolicy
from PyQt5.QtGui import QFont, QPixmap, QColor
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import MainClient
import ScheduleEditting
import AccountGeneral

class AccountSetUpPage(QWidget):

    def __init__(self, client, emailwidget):

        super().__init__()
        
        self.emailwidget=emailwidget
        self.client=client

        self.ScheduleEditWindow = None
        self.GenAccWindow= None


        #BEGINNING
        self.label_a_1=QLabel()
        self.label_a_1.setText("Welcome to AUBUS. Fill out the information below: ")
        self.label_a_1.setFont(QFont("Apple Chancery", 40))
        self.label_driver=QLabel("Can you serve as a driver?")
        self.label_driver.setFont(QFont('Courier', 10))
        self.driver_yes_or_no=QComboBox()
        self.driver_yes_or_no.setPlaceholderText("Select...")
        self.driver_yes_or_no.addItem("No :(")
        self.driver_yes_or_no.addItem("Yes!")
        self.driver_yes_or_no.currentIndexChanged.connect(self.selection_made)

        label = QLabel(self)

        pixmap = QPixmap("logo.png")
        pixmap = pixmap.scaled(150, 210, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        label.setPixmap(pixmap)

        #label.setScaledContents(True)


        self.FTFLayout = QVBoxLayout()
        self.FTFLayout.setContentsMargins(0, 0, 0, 0)
        self.FTFLayout.setSpacing(10)  

        self.FTFLayout.addWidget(self.label_a_1)
        self.FTFLayout.addWidget(label, alignment=Qt.AlignCenter)

        self.driverRowLayout = QVBoxLayout()
        self.driverRowLayout.setContentsMargins(0, 0, 0, 0)
        self.driverRowLayout.setSpacing(2)  
        self.label_driver.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        self.driver_yes_or_no.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        self.driverRowLayout.addWidget(self.label_driver)
        self.driverRowLayout.addWidget(self.driver_yes_or_no)

        self.FTFLayout.addLayout(self.driverRowLayout)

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

        self.label_am_1=QLabel("Write something about yourself!")
        self.entryboxaboutme_1=QLineEdit()

        self.label_area=QLabel("In which area do you live?")
        self.area_drop_down=QComboBox()
        self.area_drop_down.addItems(["Achrafye", "Aley", "Baabda", "Batroun", "Beqaa", "Choueifat", "Cola",
    "Dbayeh", "Doha", "Dora", "Haret Hreik", "Hazmieh", "Jal El Dib",
    "Jbeil", "Jnah", "Jounieh", "Kaslik", "Mazraa", "Nabatieh",
    "Saida", "Saifi", "Salim Salam", "Sanayeh", "Verdun", "Zouk Mikael"])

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
        self.donebutton_1.clicked.connect(lambda: MainClient.Client.onPassengerDoneButtonClick(self, self.client,self.emailwidget.text(),self.entryboxname.text(),self.entryboxlastname.text(), self.area_drop_down.currentText(), self.entryboxaboutme_1.text()))


        #ADDING WIDGETS TO FRAME LAYOUT
        self.passengerlayout.addWidget(self.label_a_name)
        self.passengerlayout.addWidget(self.entryboxname)
        self.passengerlayout.addWidget(self.label_b_name)
        self.passengerlayout.addWidget(self.entryboxlastname)
        self.passengerlayout.addWidget(self.label_area)
        self.passengerlayout.addWidget(self.area_drop_down)
        self.passengerlayout.addWidget(self.donebutton_1)








        
        #CAN BE A DRIVER

        self.label_a_name_2=QLabel("Enter your first name: ")
        self.label_a_name_2.setFont(QFont('Courier', 10))
        self.entryboxname_2=QLineEdit()

        self.label_b_name_2=QLabel("Enter your last name: ")
        self.label_b_name_2.setFont(QFont('Courier',10))
        self.entryboxlastname_2=QLineEdit()

        self.label_area_2=QLabel("In which area do you live?")
        self.label_area_2.setFont(QFont('Courier',10))
        self.area_drop_down_2=QComboBox()
        self.area_drop_down_2.addItems([
    "Achrafye", "Aley", "Baabda", "Batroun", "Beqaa", "Choueifat", "Cola",
    "Dbayeh", "Doha", "Dora", "Haret Hreik", "Hazmieh", "Jal El Dib",
    "Jbeil", "Jnah", "Jounieh", "Kaslik", "Mazraa", "Nabatieh",
    "Saida", "Saifi", "Salim Salam", "Sanayeh", "Verdun", "Zouk Mikael"
])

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
        self.donebutton_2.clicked.connect(lambda: MainClient.Client.onDriverDoneButtonClick(self,self.client,self.emailwidget.text(),self.entryboxname_2.text(),self.entryboxlastname_2.text(), self.area_drop_down_2.currentText(), self.entryboxaboutme.text(),))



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
        self.ScheduleEditWindow=ScheduleEditting.Schedule(self.client,self.emailwidget.text())
        self.ScheduleEditWindow.show()