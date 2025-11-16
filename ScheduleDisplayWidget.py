from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame, QGridLayout, QScrollArea
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt


class ScheduleDisplayWidget(QWidget):
    
    def __init__(self, schedule_data=None):
        super().__init__()
        self.schedule_data = schedule_data or {} #{} in case an error occurred in passing the sched and the value was none/empty dictionary
        self.init_frame()
    
    def init_frame(self):
        # background (main) layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(5)
        self.setLayout(main_layout)
        
        # ====== SCHEDULE FRAME ======

        schedule_frame = QFrame()
        schedule_frame.setStyleSheet("""
            QFrame {
                background-color: #f3c3c5;
                border-radius: 15px;
                padding: 15px;
            }
        """)
        schedule_frame_layout = QVBoxLayout()
        schedule_frame.setLayout(schedule_frame_layout)
        
        
        # ====== WEEKLY SCHEDULE LABEL ======

        title_label = QLabel("Weekly Schedule")
        title_label.setFont(QFont("Times New Roman", 18, QFont.Bold))
        title_label.setStyleSheet("""
            QLabel{
                color: #4b0537; 
                background: transparent;
                padding: 10px;
            }
        """)
        title_label.setAlignment(Qt.AlignCenter)
        schedule_frame_layout.addWidget(title_label)
        
        # Schedule grid
        schedule_grid = QGridLayout()
        schedule_grid.setContentsMargins(5, 5, 5, 5)
        
        # Days of the week
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
        
        # Header row
        header_style = """
            QLabel {
                color: #4b0537;
                background-color: #e0959c;
                border-radius: 8px;
                padding: 4px;
                font-weight: bold;
            }
        """
        
        day_header = QLabel("Day")
        day_header.setFont(QFont("Times New Roman", 14, QFont.Bold))
        day_header.setStyleSheet(header_style)
        day_header.setAlignment(Qt.AlignCenter)
        schedule_grid.addWidget(day_header, 0, 0)
        
        arrival_header = QLabel("Arrival Time")
        arrival_header.setFont(QFont("Times New Roman", 14, QFont.Bold))
        arrival_header.setStyleSheet(header_style)
        arrival_header.setAlignment(Qt.AlignCenter)
        schedule_grid.addWidget(arrival_header, 0, 1)
        
        departure_header = QLabel("Departure Time")
        departure_header.setFont(QFont("Times New Roman", 14, QFont.Bold))
        departure_header.setStyleSheet(header_style)
        departure_header.setAlignment(Qt.AlignCenter)
        schedule_grid.addWidget(departure_header, 0, 2)
        
        # Cell style
        cell_style = """
            QLabel {
                color: #4b0537;
                background-color: #fadad9;
                border-radius: 8px;
                padding: 4px;
            }
        """
        
        day_cell_style = """
            QLabel {
                color: #4b0537;
                background-color: #fde9df;
                border-radius: 8px;
                padding: 4px;
                font-weight: bold;
            }
        """
        
        # Populate schedule
        for i, day in enumerate(days, start=1):
            # Day label
            day_label = QLabel(day)
            day_label.setFont(QFont("Times New Roman", 13))
            day_label.setStyleSheet(day_cell_style)
            day_label.setAlignment(Qt.AlignCenter)
            schedule_grid.addWidget(day_label, i, 0)
            
            # Get times from schedule data
            if day in self.schedule_data:
                arrival_time, departure_time = self.schedule_data[day]
            else:
                arrival_time = "Not set"
                departure_time = "Not set"
            
            # Arrival time label
            arrival_label = QLabel(arrival_time)
            arrival_label.setFont(QFont("Times New Roman", 12))
            arrival_label.setStyleSheet(cell_style)
            arrival_label.setAlignment(Qt.AlignCenter)
            arrival_label.setWordWrap(True)
            schedule_grid.addWidget(arrival_label, i, 1)
            
            # Departure time label
            departure_label = QLabel(departure_time)
            departure_label.setFont(QFont("Times New Roman", 12))
            departure_label.setStyleSheet(cell_style)
            departure_label.setAlignment(Qt.AlignCenter)
            departure_label.setWordWrap(True)
            schedule_grid.addWidget(departure_label, i, 2)
        
        # Set column stretch to make columns equal width
        schedule_grid.setColumnStretch(0, 1)
        schedule_grid.setColumnStretch(1, 2)
        schedule_grid.setColumnStretch(2, 2)
        
        schedule_frame_layout.addLayout(schedule_grid)
        main_layout.addWidget(schedule_frame)
    
    def update_schedule(self, schedule_data):
        """
        Update the schedule display with new data.
        schedule_data should be a dict like:
        {'Monday': ('8:00AM --> 9:00AM', '5:00PM --> 6:00PM'), ...}
        """
        self.schedule_data = schedule_data
        # Clear and rebuild the UI
        for i in reversed(range(self.layout().count())): 
            self.layout().itemAt(i).widget().setParent(None)
        self.init_ui()

