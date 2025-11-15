from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import sys
import socket
import json
import UI_buttons
import MainClient


class Schedule(QWidget):

    def __init__(self, client, email):
        super().__init__()


        self.ScheduleFrame=QFrame()
        self.SFL=QVBoxLayout()
        self.ScheduleFrame.setLayout(self.SFL)
        self.ScheduleFrame.setStyleSheet("""

                QFrame{
                
                        background-color: #fde9df;
                        border: 2px solid #555;
                        border-radius: 8px;
                        border-color: #fde9df
                
                }
        
        """)

        self.layout=QVBoxLayout()
        self.layout.addWidget(self.ScheduleFrame)

        self.label_d1=QLabel("Fill out the following according to your commuting times to and from AUB:")
        self.label_d1.setFont(QFont('Courier', 25))

        self.label_1=QLabel("Going to AUB: ")
        self.label_1.setFont(QFont('Courier', 20))

        self.monday=QLabel("Monday: ")
        self.mondaycombo=QComboBox()
        self.mondaycombo.addItems(['7:00AM --> 8:00AM', '8:00AM --> 9:00AM', '9:00AM --> 10:00AM', '10:00AM --> 11:00AM', '11:00AM --> 12:00AM', '1:00PM --> 2:00PM', '2:00PM --> 3:00PM', '3:00PM --> 4:00PM', '4:00PM --> 5:00PM', '5:00PM --> 6:00PM', '6:00PM --> 7:00PM', '7:00PM --> 8:00PM'])

        self.tuesday=QLabel("Tuesday: ")
        self.tuesdaycombo=QComboBox()
        self.tuesdaycombo.addItems(['7:00AM --> 8:00AM', '8:00AM --> 9:00AM', '9:00AM --> 10:00AM', '10:00AM --> 11:00AM', '11:00AM --> 12:00AM', '1:00PM --> 2:00PM', '2:00PM --> 3:00PM', '3:00PM --> 4:00PM', '4:00PM --> 5:00PM', '5:00PM --> 6:00PM', '6:00PM --> 7:00PM', '7:00PM --> 8:00PM'])

        self.wednesday=QLabel("Wednesday: ")
        self.wednesdaycombo=QComboBox()
        self.wednesdaycombo.addItems(['7:00AM --> 8:00AM', '8:00AM --> 9:00AM', '9:00AM --> 10:00AM', '10:00AM --> 11:00AM', '11:00AM --> 12:00AM', '1:00PM --> 2:00PM', '2:00PM --> 3:00PM', '3:00PM --> 4:00PM', '4:00PM --> 5:00PM', '5:00PM --> 6:00PM', '6:00PM --> 7:00PM', '7:00PM --> 8:00PM'])

        self.thursday=QLabel("Thursday: ")
        self.thursdaycombo=QComboBox()
        self.thursdaycombo.addItems(['7:00AM --> 8:00AM', '8:00AM --> 9:00AM', '9:00AM --> 10:00AM', '10:00AM --> 11:00AM', '11:00AM --> 12:00AM', '1:00PM --> 2:00PM', '2:00PM --> 3:00PM', '3:00PM --> 4:00PM', '4:00PM --> 5:00PM', '5:00PM --> 6:00PM', '6:00PM --> 7:00PM', '7:00PM --> 8:00PM'])


        self.friday=QLabel("Friday: ")
        self.fridaycombo=QComboBox()
        self.fridaycombo.addItems(['7:00AM --> 8:00AM', '8:00AM --> 9:00AM', '9:00AM --> 10:00AM', '10:00AM --> 11:00AM', '11:00AM --> 12:00AM', '1:00PM --> 2:00PM', '2:00PM --> 3:00PM', '3:00PM --> 4:00PM', '4:00PM --> 5:00PM', '5:00PM --> 6:00PM', '6:00PM --> 7:00PM', '7:00PM --> 8:00PM'])


        self.label_d2=QLabel("Leaving AUB: ")
        self.label_d2.setFont(QFont('Courier', 20))
        self.monday2=QLabel("Monday: ")
        self.mondaycombo2=QComboBox()
        self.mondaycombo2.addItems(['7:00AM --> 8:00AM', '8:00AM --> 9:00AM', '9:00AM --> 10:00AM', '10:00AM --> 11:00AM', '11:00AM --> 12:00AM', '1:00PM --> 2:00PM', '2:00PM --> 3:00PM', '3:00PM --> 4:00PM', '4:00PM --> 5:00PM', '5:00PM --> 6:00PM', '6:00PM --> 7:00PM', '7:00PM --> 8:00PM'])

        self.tuesday2=QLabel("Tuesday: ")
        self.tuesdaycombo2=QComboBox()
        self.tuesdaycombo2.addItems(['7:00AM --> 8:00AM', '8:00AM --> 9:00AM', '9:00AM --> 10:00AM', '10:00AM --> 11:00AM', '11:00AM --> 12:00AM', '1:00PM --> 2:00PM', '2:00PM --> 3:00PM', '3:00PM --> 4:00PM', '4:00PM --> 5:00PM', '5:00PM --> 6:00PM', '6:00PM --> 7:00PM', '7:00PM --> 8:00PM'])

        self.wednesday2=QLabel("Wednesday: ")
        self.wednesdaycombo2=QComboBox()
        self.wednesdaycombo2.addItems(['7:00AM --> 8:00AM', '8:00AM --> 9:00AM', '9:00AM --> 10:00AM', '10:00AM --> 11:00AM', '11:00AM --> 12:00AM', '1:00PM --> 2:00PM', '2:00PM --> 3:00PM', '3:00PM --> 4:00PM', '4:00PM --> 5:00PM', '5:00PM --> 6:00PM', '6:00PM --> 7:00PM', '7:00PM --> 8:00PM'])

        self.thursday2=QLabel("Thursday: ")
        self.thursdaycombo2=QComboBox()
        self.thursdaycombo2.addItems(['7:00AM --> 8:00AM', '8:00AM --> 9:00AM', '9:00AM --> 10:00AM', '10:00AM --> 11:00AM', '11:00AM --> 12:00AM', '1:00PM --> 2:00PM', '2:00PM --> 3:00PM', '3:00PM --> 4:00PM', '4:00PM --> 5:00PM', '5:00PM --> 6:00PM', '6:00PM --> 7:00PM', '7:00PM --> 8:00PM'])


        self.friday2=QLabel("Friday: ")
        self.fridaycombo2=QComboBox()
        self.fridaycombo2.addItems(['7:00AM --> 8:00AM', '8:00AM --> 9:00AM', '9:00AM --> 10:00AM', '10:00AM --> 11:00AM', '11:00AM --> 12:00AM', '1:00PM --> 2:00PM', '2:00PM --> 3:00PM', '3:00PM --> 4:00PM', '4:00PM --> 5:00PM', '5:00PM --> 6:00PM', '6:00PM --> 7:00PM', '7:00PM --> 8:00PM'])

        self.savechanges=QPushButton("Save changes...")
        self.savechanges.clicked.connect(lambda: self.times_chosen(email, client))
        #client.updateSchedule(email)

        self.SFL.addWidget(self.label_d1)

        self.SFL.addWidget(self.label_1)

        self.SFL.addWidget(self.monday)
        self.SFL.addWidget(self.mondaycombo)
        self.SFL.addWidget(self.tuesday)
        self.SFL.addWidget(self.tuesdaycombo)
        self.SFL.addWidget(self.wednesday)
        self.SFL.addWidget(self.wednesdaycombo)
        self.SFL.addWidget(self.thursday)
        self.SFL.addWidget(self.thursdaycombo)
        self.SFL.addWidget(self.friday)
        self.SFL.addWidget(self.fridaycombo)

        self.SFL.addWidget(self.label_d2)

        self.SFL.addWidget(self.monday2)
        self.SFL.addWidget(self.mondaycombo2)
        self.SFL.addWidget(self.tuesday2)
        self.SFL.addWidget(self.tuesdaycombo2)
        self.SFL.addWidget(self.wednesday2)
        self.SFL.addWidget(self.wednesdaycombo2)
        self.SFL.addWidget(self.thursday2)
        self.SFL.addWidget(self.thursdaycombo2)
        self.SFL.addWidget(self.friday2)
        self.SFL.addWidget(self.fridaycombo2)

        self.SFL.addWidget(self.savechanges)

        self.setLayout(self.layout)


    def times_chosen(self, email, client):
        print(email)
        monday_arrival=self.mondaycombo.currentText()
        tuesday_arrival=self.tuesdaycombo.currentText()
        wednesday_arrival=self.wednesdaycombo.currentText()
        thursday_arrival=self.thursdaycombo.currentText()
        friday_arrival=self.fridaycombo.currentText()
        monday_departure=self.mondaycombo2.currentText()
        tuesday_departure=self.tuesdaycombo2.currentText()
        wednesday_departure=self.wednesdaycombo2.currentText()
        thursday_departure=self.thursdaycombo2.currentText()
        friday_departure=self.fridaycombo2.currentText()

        Schedule={'Monday':(monday_arrival,monday_departure), 'Tuesday':(tuesday_arrival,tuesday_departure), 'Wednesday':(wednesday_arrival,wednesday_departure), 'Thursday':(thursday_arrival,thursday_departure), 'Friday':(friday_arrival,friday_departure)}
        client.updateSchedule(email, Schedule)
        self.hide()