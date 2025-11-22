from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame, QPushButton
from PyQt5.QtGui import QFont, QPixmap
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QSizePolicy
import sys
from RatingStars import RatingStars
from weatherWidget import WeatherWidget
import UI_buttons
import MainClient
from ScheduleDisplayWidget import ScheduleDisplayWidget
from NotificationsFrame import NotificationsWidget


class DisplayDriverProfile(QWidget):

    def __init__(self, generalAccWindow, client, email):
        super().__init__()
        self.client = client
        self.generalAccountWindow = generalAccWindow
        self.email = email

        # ====== MAIN WINDOW ======

        self.setWindowTitle("Driver Profile Page")
        self.mainLayout = QVBoxLayout()
        self.mainLayout.setContentsMargins(0, 0, 0, 0)
        self.setLayout(self.mainLayout)

        # ====== BACKGROUND FRAME ======

        self.background_frame = QFrame()
        self.background_frame_layout = QVBoxLayout()
        self.background_frame.setLayout(self.background_frame_layout)
        self.background_frame_layout.setSpacing(12)
        self.mainLayout.addWidget(self.background_frame)
        self.background_frame.setStyleSheet("""

                QFrame{

                    background-color:#fadad9;
                    padding:30px;
                }
                """)
        
        # ====== SCHEDULE AND NOTIFICATIONS FRAME ======
        
        self.schedule_and_notifications_frame=QFrame()
        self.schedule_and_notifications_layout=QHBoxLayout()
        self.schedule_and_notifications_frame.setLayout(self.schedule_and_notifications_layout)
        self.schedule_and_notifications_frame.setContentsMargins(0,0,0,0)
        self.schedule_and_notifications_layout.setSpacing(15)

        self.schedule_and_notifications_frame.setStyleSheet("""
                QFrame{
                    background-color: transparent;
                    padding: 0px;
                }
                """)

        # ====== CREATE ALL SECTIONS THROUGH THEIR FUNCTION CALLS ======

        self.create_go_back_button()
        self.create_header_frame()
        #self.create_edit_buttons()
        self.create_schedule_frame()
        #self.create_notifications_frame()

        #add schedule and notifications widget at the end
        self.background_frame_layout.addWidget(self.schedule_and_notifications_frame)

    def create_go_back_button(self):
        
        gobackbutton_si = QPushButton("<")
        gobackbutton_si.clicked.connect(lambda: UI_buttons.onClickGBB(self, self.generalAccountWindow))
        gobackbutton_si.setMaximumSize(40, 40)
        gobackbutton_si.setStyleSheet("""
             QPushButton {
                background-color: #FFB6C1;
                border: none;
                border-radius: 15px;
                padding: 8px 15px;
                font-family: 'Times New Roman';
                font-size: 10pt;
                font-weight: 500;
                color: #4b0537;
                }
            QPushButton:hover {
                background-color: #d78289;
                color: white;
                }
            QPushButton:pressed {
                background-color: #c65c69;
                padding: 9px 14px 7px 16px;  /* shifts content down/right slightly */
                }
            """)

        self.background_frame_layout.addWidget(gobackbutton_si)

    def create_header_frame(self):
        """Creates the header frame containing profile info, weather widgets, and logo"""

        # ====== HEADER FRAME (contains all frames of the header -- the info frame and the logo --)======

        header_frame = QFrame()
        header_frame_layout = QHBoxLayout()
        header_frame.setLayout(header_frame_layout)
        header_frame_layout.setContentsMargins(0, 0, 0, 0)
        header_frame_layout.setSpacing(30)
        header_frame.setStyleSheet("""
                QFrame{
                    border-radius:20px;
                    padding:0px; /*put this to 0 bec frames have an automatic padding added which we dnt need in this case*/
                }
                """)
        header_frame.setFixedHeight(200)

        self.background_frame_layout.addWidget(header_frame, alignment=Qt.AlignTop)

        # ====== INFO FRAME (name, rating, and about me) ======

        info_frame = QFrame()
        info_frame_layout = QHBoxLayout()
        info_frame.setLayout(info_frame_layout)
        info_frame_layout.setSpacing(15)
        info_frame.setStyleSheet("""
                QFrame{
                    background-color:#f3c3c5;
                    border-radius:20px;
                    padding:10px;
                }
                """)
        info_frame.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)

        # ====== THE NAME LABEL ======

        name_label = QLabel(self.client.request_first_name(self.email).decode('utf-8'))
        name_label.setStyleSheet("""
            QLabel {
                    color:"#4b0537";
                    background:transparent;
                }
        """)
        name_label.setFont(QFont("Times New Roman", 25))

        # ====== NAME + STARS ======

        name_stars_frame = QFrame()
        name_stars_layout = QVBoxLayout()
        name_stars_frame.setLayout(name_stars_layout)
        name_stars_layout.setContentsMargins(5, 5, 5, 5)
        name_stars_layout.setSpacing(8)
        name_stars_layout.addWidget(name_label, alignment=Qt.AlignHCenter)

        # ====== RATING STARS ======

        try:
            rating_bytes = self.client.request_rating(self.email)
            rating_str = rating_bytes.decode('utf-8')
            print(rating_str)
            driver_rating = float(rating_str)

        except Exception as e:
            print("Error fetching rating:", e)
            driver_rating = 0.0
        
        stars = RatingStars(float(driver_rating), max_stars=5, star_size=22, color="#d481a1")
        name_stars_layout.addWidget(stars, alignment=Qt.AlignHCenter)
        name_stars_layout.addStretch()
        info_frame_layout.addWidget(name_stars_frame, alignment=Qt.AlignVCenter | Qt.AlignHCenter)

        # ====== ABOUT ME FRAME ======

        AboutMe_frame = QFrame()
        AboutMe_frame_layout = QVBoxLayout()
        AboutMe_frame.setLayout(AboutMe_frame_layout)
        AboutMe_frame_layout.setSpacing(10)
        AboutMe_frame.setStyleSheet("""
            QFrame{
                background-color:#e0959c;
                border-radius:27px;
                                }
            """)

        # === "About me:" ===

        aboutMeTitle_label = QLabel("About me:")
        aboutMeTitle_label.setStyleSheet("""
            QLabel {
                    color:"#4b0537";
                    background:transparent;
                                 }
                                 """)
        aboutMeTitle_label.setFont(QFont("Times New Roman", 20))
        AboutMe_frame_layout.addWidget(aboutMeTitle_label, alignment=Qt.AlignTop)

        # === ACTUAL ABOUT ME TEXT ===

        aboutMe_label = QLabel(self.client.request_about_me(self.email).decode('utf-8'))
        aboutMe_label.setStyleSheet("""
            QLabel {
                    color:"#4b0537";
                    background:transparent;
                                 }
                                 """)
        aboutMe_label.setFont(QFont("Times New Roman", 15))
        aboutMe_label.setWordWrap(True)
        AboutMe_frame_layout.addWidget(aboutMe_label)

        info_frame_layout.addWidget(AboutMe_frame, alignment=Qt.AlignVCenter | Qt.AlignLeft)
        header_frame_layout.addWidget(info_frame, alignment=Qt.AlignTop | Qt.AlignLeft)

        # ====== WEATHER API ======

        # weather at aub
        aub_weather = WeatherWidget(location_name="AUB")
        header_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        aub_weather.setFixedHeight(150)
        header_frame_layout.addWidget(aub_weather, alignment=Qt.AlignVCenter)

        # weather at driver's home
        home_weather = WeatherWidget(location_name=self.client.request_area(self.email).decode('utf-8'))
        header_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        home_weather.setFixedHeight(150)
        header_frame_layout.addWidget(home_weather, alignment=Qt.AlignVCenter)

        # ====== LOGO ======

        label = QLabel()
        pixmap = QPixmap("logo.png")
        pixmap = pixmap.scaled(250, 250, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        label.setPixmap(pixmap)
        header_frame_layout.addWidget(label, alignment=Qt.AlignTop)

    def create_edit_buttons(self):
        buttons_row=QHBoxLayout()

        editprofile_button = QPushButton("Edit Profile")
        editprofile_button.setStyleSheet("""
            QPushButton {
                background-color: #FFB6C1;
                border: none;
                border-radius: 15px;
                padding: 8px 15px;
                font-family: 'Times New Roman';
                font-size: 10pt;
                font-weight: 500;
                color: #4b0537;
                }
            QPushButton:hover {
                background-color: #d78289;
                color: white;
                }
            QPushButton:pressed {
                background-color: #c65c69;
                padding: 9px 14px 7px 16px;  /* shifts content down/right slightly */
                }
            """)

        edit_schedule_button=QPushButton("Edit Schedule")
        edit_schedule_button.setStyleSheet("""
            QPushButton {
                background-color: #FFB6C1;
                border: none;
                border-radius: 15px;
                padding: 8px 15px;
                font-family: 'Times New Roman';
                font-size: 10pt;
                font-weight: 500;
                color: #4b0537;
                }
            QPushButton:hover {
                background-color: #d78289;
                color: white;
                }    
            QPushButton:pressed {
                background-color: #c65c69;
                padding: 9px 14px 7px 16px;  /* shifts content down/right slightly */
                }
            """)

        buttons_row.addWidget(editprofile_button)
        buttons_row.addWidget(edit_schedule_button)
        self.background_frame_layout.addLayout(buttons_row)
        

    def create_schedule_frame(self):
        self.schedule_widget = ScheduleDisplayWidget(self.client.request_schedule(self.email).decode('utf-8'))
        self.schedule_and_notifications_layout.addWidget(self.schedule_widget)

    def create_notifications_frame(self):

        self.notifications = NotificationsWidget()
        self.client.notifications_widget=self.notifications
        self.notifications.on_request_accepted = lambda booking_id, sender_email: self.client.accept_ride(booking_id)
        self.notifications.on_request_rejected = lambda booking_id, sender_email: self.client.reject_ride(booking_id)
        #self.notifications.add_notification("Lina Haidar", 4.8, "lh44@mail.aub.edu")
        #self.notifications.add_notification("Karim Ch.", 3.9, "kc22@mail.aub.edu")
        #self.notifications.add_notification("Sara Mahmoud", 4.5, "sm99@mail.aub.edu")
        #self.notifications.add_notification("Omar Hassan", 4.2, "oh77@mail.aub.edu")
        #self.notifications.add_notification("Nour Ali", 4.9, "na55@mail.aub.edu")
        self.schedule_and_notifications_layout.addWidget(self.notifications)
    
    

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # generalAccWindow=AccountGeneral()
    # window = DisplayDriverProfile(generalAccWindow, client, email)
    # window.show()
    sys.exit(app.exec_())