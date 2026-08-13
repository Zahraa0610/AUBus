from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame, QPushButton, QStackedWidget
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
from EditProfileWindow import EditProfileWindow
from chatWindow import chatWindow
from p2p_chat import P2PChatNode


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
                    padding:12px;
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
        self.create_edit_buttons()
        self.create_schedule_frame()
        self.create_notifications_frame()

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
                    padding:0px;
                }
                """)
        #header_frame.setFixedHeight(200)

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

        self.name_label = QLabel(self.client.request_first_name(self.email).decode('utf-8'))
        self.name_label.setStyleSheet("""
            QLabel {
                    color:"#4b0537";
                    background:transparent;
                }
        """)
        self.name_label.setFont(QFont("Times New Roman", 25))

        # ====== NAME + STARS ======

        name_stars_frame = QFrame()
        name_stars_layout = QVBoxLayout()
        name_stars_frame.setLayout(name_stars_layout)
        name_stars_layout.setContentsMargins(5, 5, 5, 5)
        name_stars_layout.setSpacing(8)
        name_stars_layout.addWidget(self.name_label, alignment=Qt.AlignHCenter)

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

        self.aboutMe_label = QLabel(self.client.request_about_me(self.email).decode('utf-8'))
        self.aboutMe_label.setStyleSheet("""
            QLabel {
                    color:"#4b0537";
                    background:transparent;
                                 }
                                 """)
        self.aboutMe_label.setFont(QFont("Times New Roman", 15))
        self.aboutMe_label.setWordWrap(True)
        AboutMe_frame_layout.addWidget(self.aboutMe_label)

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
        pixmap = pixmap.scaled(150, 150, Qt.KeepAspectRatio, Qt.SmoothTransformation)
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


        edit_schedule_button.clicked.connect(lambda: self.edit_sched_button_clicked(self.client, self.email))
        editprofile_button.clicked.connect(self.open_edit_profile_window)
        
        # Toggle button for map/chat
        self.map_button = QPushButton("View Map & Chat")
        self.map_button.setEnabled(False)  # Disabled until ride confirmed
        self.map_button.setStyleSheet("""
            QPushButton {
                border: none;
                border-radius: 15px;
                padding: 8px 15px;
                font-family: 'Times New Roman';
                font-size: 10pt;
                font-weight: 500;
                background-color: #ffe4ed;  
                color: #d4a5b0;
            }
            QPushButton:enabled {
                background-color: #FFB6C1;
                color: #4b0537;
            }
            QPushButton:enabled:hover {
                background-color: #d78289;
                color: white;
            }
            QPushButton:enabled:pressed {
                background-color: #c65c69;
            }
        """)
        self.map_button.clicked.connect(self.on_map_button_clicked)
        buttons_row.addWidget(self.map_button)

        buttons_row.addWidget(editprofile_button)
        buttons_row.addWidget(edit_schedule_button)
        self.background_frame_layout.addLayout(buttons_row)
        

    def create_schedule_frame(self):
        # Create stacked widget for schedule area (toggles between schedule and map+chat)
        self.schedule_stack = QStackedWidget()
            
        # Page 0: Schedule widget
        self.schedule_widget = ScheduleDisplayWidget(self.client.request_schedule(self.email))
        self.schedule_stack.addWidget(self.schedule_widget)
        
        # Page 1: Map + Chat widget (empty at start, created when ride confirmed)
        self.map_chat_page = QWidget()
        self.map_chat_layout = QVBoxLayout(self.map_chat_page)
        self.map_chat_layout.setContentsMargins(0, 0, 0, 0)
        self.schedule_stack.addWidget(self.map_chat_page)
            
        # Add the stacked widget to the layout
        self.schedule_and_notifications_layout.addWidget(self.schedule_stack)

    def create_notifications_frame(self):

        self.notifications = NotificationsWidget()
        self.client.notifications_widget=self.notifications
        self.notifications.on_request_accepted = lambda booking_id, sender_email: self.client.accept_ride(booking_id)
        self.notifications.on_request_rejected = lambda booking_id, sender_email: self.client.reject_ride(booking_id)
        self.notifications.ride_confirmed_signal.connect(self.on_ride_confirmed)
        
        self.schedule_and_notifications_layout.addWidget(self.notifications)

    def on_ride_confirmed(self, passenger_name, passenger_email, passenger_rating, origin, destination, date, time):
        """Called when ride is confirmed - enable map button"""
        # Store ride info
        self.confirmed_ride_info = {
            'name': passenger_name,
            'email': passenger_email,
            'origin': origin,
            'destination': destination
        }
            
        # Enable the map button
        self.map_button.setEnabled(True)
        print(f"Ride confirmed with {passenger_name}")

        

    def _create_map_chat_widgets(self):
        """Create map and chat widgets once"""
        if hasattr(self, '_map_chat_created'):
            return  # Already created
        
        origin = self.confirmed_ride_info.get('origin', '')
        destination = self.confirmed_ride_info.get('destination', '')
        passenger_name = self.confirmed_ride_info.get('name', '')
        passenger_email = self.confirmed_ride_info.get('email', '')
        
        # Clear layout
        for i in reversed(range(self.map_chat_layout.count())):
            item = self.map_chat_layout.itemAt(i)
            if item.widget():
                item.widget().setParent(None)
        
        # Import MapWindow
        from map_window import MapWindow
        
        # Create map widget with fixed size
        map_widget = MapWindow(origin, destination, parent=self)
        map_widget.setFixedSize(450,400)  # Fixed size so chat button has space
        self.map_chat_layout.addWidget(map_widget)
        
        # Hide the top bar (first item in the map widget's layout)
        map_layout = map_widget.layout()
        if map_layout and map_layout.count() > 0:
            top_bar_item = map_layout.itemAt(0)
            if top_bar_item:
                # Hide all widgets in the top bar
                for i in range(top_bar_item.count()):
                    widget = top_bar_item.itemAt(i).widget()
                    if widget:
                        widget.hide()
        
        # Add chat button
        chat_button = QPushButton(f"Chat with {passenger_name}")
        chat_button.setFont(QFont("Times New Roman", 14, QFont.Bold))
        chat_button.setFixedHeight(50)  # Fixed height for button
        chat_button.setStyleSheet("""
            QPushButton {
                background-color: #d481a1;
                color: white;
                border: none;
                border-radius: 12px;
                padding: 12px 20px;
            }
            QPushButton:hover {
                background-color: #c06a8a;
            }
            QPushButton:pressed {
                background-color: #a85a7a;
            }
        """)
        chat_button.clicked.connect(lambda: self.chatbuttonclicked())
        self.map_chat_layout.addWidget(chat_button)

        self.map_chat_layout.addStretch()
        
        self._map_chat_created = True

    def on_map_button_clicked(self):
        """When map button is clicked, create widgets if needed and toggle"""
    
        if not hasattr(self, 'confirmed_ride_info'):
            print("No confirmed booking")
            return
        
        # Create widgets on first click
        if not hasattr(self, '_map_chat_created'):
            self._create_map_chat_widgets()
        
        # Toggle between views
        if self.schedule_stack.currentIndex() == 0:
            self.schedule_stack.setCurrentIndex(1)
            self.map_button.setText("📅 View Schedule")
            print("Switched to map view")
        else:
            self.schedule_stack.setCurrentIndex(0)
            self.map_button.setText("🗺 View Map & Chat")
            print("Switched to schedule view")
    


    def open_edit_profile_window(self):
        """Open the edit profile window"""
        from EditProfileWindow import EditProfileWindow
        print("Edit profile has been clicked.")
        # Get current values
        current_first_name = self.client.request_first_name(self.email).decode('utf-8')
        current_last_name = self.client.request_last_name(self.email).decode('utf-8')
        current_about_me = self.client.request_about_me(self.email).decode('utf-8')
        
        # Create and show edit window
        self.edit_window = EditProfileWindow(
            self.client,
            self.email,
            current_first_name,
            current_last_name,
            current_about_me,
            parent=self
        )
        
        # Connect signal to refresh profile
        self.edit_window.profile_updated.connect(lambda: self.refresh_profile_display())
        
        self.edit_window.show()
        print("Window has been shown")

    def refresh_profile_display(self):
        """Refresh the profile display after editing"""
        print("Refreshing profile display...")
        
        # Get updated values from server
        updated_first_name = self.client.request_first_name(self.email).decode('utf-8')
        updated_about_me = self.client.request_about_me(self.email).decode('utf-8')
        
        # Find and update the name label in header frame
        # You'll need to store references to these widgets in create_header_frame
        if hasattr(self, 'name_label'):
            self.name_label.setText(updated_first_name)
        
        if hasattr(self, 'aboutMe_label'):
            self.aboutMe_label.setText(updated_about_me)
        
        print("Profile display refreshed!")

    def edit_sched_button_clicked(self, client, email):
        from ScheduleEditting import Schedule
        self.schedule_window=Schedule(client, email)
        self.schedule_window.show()

    def chatbuttonclicked(self):
        if not hasattr(self, "p2p_node") or self.p2p_node is None:
            self.p2p_node = P2PChatNode(listen_port=6002)
            self.p2p_node.start_listener()
            print("Driver P2P listener started on port 6002")
        booking=self.client.request_current_booking_info(self.email)
        passenger_email=booking.get("passenger_email")
        ride_id =  booking.get("ride_id")                

        self.chat_window = chatWindow(
            p2p_node=self.p2p_node,
            client=self.client,
            my_email=self.email,    
            peer_email=passenger_email,   
            ride_id=ride_id,
        )
        self.chat_window.show()