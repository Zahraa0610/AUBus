from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame, QPushButton
from PyQt5.QtGui import QFont, QPixmap
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QSizePolicy #this is to help me resize the frames or keep them fixed no matter the user's window size
import sys
from RatingStars import RatingStars
from weatherWidget import WeatherWidget
import UI_buttons
import MainClient



class DisplayDriverProfile(QWidget):#QWidget inside to indicate that it's a widget

    def __init__(self, generalAccWindow, client, email):#key to be able to reach the user's info
        super().__init__() # default constructor
        self.client=client
        self.generalAccountWindow=generalAccWindow
        self.email=email

        # ====== MAIN WINDOW ======

        self.setWindowTitle("Driver Profile Page")#title of the main window
        self.mainLayout=QVBoxLayout() #layout of how the main window
        self.mainLayout.setContentsMargins(0, 0, 0, 0)#removes empty spacing at edges
        self.setLayout(self.mainLayout)


        # ====== BACKGROUND FRAME ====== (the colored pink background of the whole screen)

        background_frame=QFrame() #this is the main frame(the colored background)
        background_frame_layout=QVBoxLayout()#layout of main frame, i need three other frames stacked vertically inside this
        background_frame.setLayout(background_frame_layout)
        background_frame_layout.setSpacing(12)
        self.mainLayout.addWidget(background_frame)#putting the frame in the main window
        background_frame.setStyleSheet("""

                QFrame{

                    background-color:#fadad9;
                    padding:30px;


                }

                """)
        
        # ====== GO BACK BUTTON ======
        
        gobackbutton_si=QPushButton("<")
        #gobackbutton_si.clicked.connect(lambda: UI_buttons.onClickGBB(self, generalAccWindow))
        gobackbutton_si.setMaximumSize(30, 30)
        gobackbutton_si.setStyleSheet(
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

        background_frame_layout.addWidget(gobackbutton_si)

        # ====== HEADER FRAME (contains all frames of the header -- the info frame and the logo --)======

        header_frame=QFrame()
        header_frame_layout=QHBoxLayout()
        header_frame.setLayout(header_frame_layout)
        header_frame_layout.setContentsMargins(0,0,0,0)
        header_frame_layout.setSpacing(30)
        header_frame.setStyleSheet("""

                QFrame{
                    
                    border-radius:20px;
                    padding:0px; /*put this to 0 bec frames have an automatic padding added which we dnt need in this case*/
                }

                """)
        header_frame.setFixedHeight(200)
        
        background_frame_layout.addWidget(header_frame, alignment=Qt.AlignTop)

        
        # ====== INFO FRAME (name, rating, and about me) ======

        info_frame=QFrame() #this is the first frame (horizontal one at the top)
        info_frame_layout=QHBoxLayout() #horizontal bec it has the pfp then on its right is the name, rating, and abt me
        info_frame.setLayout(info_frame_layout)
        info_frame_layout.setSpacing(15) #sets 12px of space between inner widgets/frames/elements
        info_frame.setStyleSheet("""

                QFrame{

                    background-color:#f3c3c5;
                    border-radius:20px;
                    padding:10px;


                }

                """)

        #info_frame.setFixedHeight(200) 
        info_frame.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed) #this makes the frame expand horizontally to the ends of the screen
                                                                        #no matter the user's window size, but stays fixed vertically
        
        

        # ====== THE NAME LABEL ======

        name_label=QLabel(self.client.request_first_name(email).decode('utf-8')) #name label
        name_label.setStyleSheet("""
            QLabel {
                    color:"#4b0537";
                    background:transparent;
                                 }
                                 """)
        name_label.setFont(QFont("Times New Roman", 25))
        #name_label.setText(get_name(email)) <--- replace "driver's name" in the line above with this


        # ====== NAME + STARS ======

        name_stars_frame=QFrame()
        name_stars_layout=QVBoxLayout()
        name_stars_frame.setLayout(name_stars_layout)

        name_stars_layout.setContentsMargins(5, 5, 5, 5)
        name_stars_layout.setSpacing(8)

        name_stars_layout.addWidget(name_label, alignment=Qt.AlignHCenter)


        # ====== RATING STARS ======

        # Add the rating stars (example with 4.5 rating)
        driver_rating = 5  # This would come from your database/user data
        stars = RatingStars(driver_rating, max_stars=5, star_size=22, color="#d481a1")
        name_stars_layout.addWidget(stars, alignment=Qt.AlignHCenter)
        name_stars_layout.addStretch()  # Push everything to the left

        info_frame_layout.addWidget(name_stars_frame, alignment=Qt.AlignVCenter | Qt.AlignHCenter)


        # ====== ABOUT ME FRAME ======

        AboutMe_frame=QFrame()
        AboutMe_frame_layout=QVBoxLayout()
        AboutMe_frame.setLayout(AboutMe_frame_layout)
        AboutMe_frame_layout.setSpacing(10)

        #AboutMe_frame_layout.setContentsMargins(15, 15, 15, 15)
        AboutMe_frame.setStyleSheet("""
            QFrame{
                background-color:#e0959c;
                border-radius:27px;
                                }
            """)
        
        # === "About me:" ===

        aboutMeTitle_label=QLabel("About me:")
        aboutMeTitle_label.setStyleSheet("""
            QLabel {
                    color:"#4b0537";
                    background:transparent;
                                 }
                                 """)
        aboutMeTitle_label.setFont(QFont("Times New Roman", 20))
        AboutMe_frame_layout.addWidget(aboutMeTitle_label, alignment=Qt.AlignTop)

        # === ACTUAL ABOUT ME TEXT ===

        aboutMe_label=QLabel(self.client.request_about_me(email).decode('utf-8'))
        aboutMe_label.setStyleSheet("""
            QLabel {
                    color:"#4b0537";
                    background:transparent;
                                 }
                                 """)
        aboutMe_label.setFont(QFont("Times New Roman", 15))
        aboutMe_label.setWordWrap(True)
        AboutMe_frame_layout.addWidget(aboutMe_label)

        info_frame_layout.addWidget(AboutMe_frame, alignment=Qt.AlignVCenter | Qt.AlignLeft)#add about me frame to info frame

        header_frame_layout.addWidget(info_frame, alignment=Qt.AlignTop | Qt.AlignLeft)#add info frame to header


        # ====== WEATHER API ======

        weather_frame=QFrame()
        weather_frame_layout=QVBoxLayout()
        weather_frame.setLayout(weather_frame_layout)

        # Suppose you already have: driver_area = "Jal El Dib"   # (string)
        home_weather = WeatherWidget(location_name=self.client.request_Area(email).decode('utf-8'))  # resolves name -> coords
        #weather.setFixedWidth(180)
        header_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        home_weather.setFixedHeight(150)
        header_frame_layout.addWidget(home_weather, alignment= Qt.AlignVCenter)


        # ====== LOGO ======

        label = QLabel()

        pixmap = QPixmap("logo.png")
        pixmap = pixmap.scaled(250, 250, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        label.setPixmap(pixmap)
        header_frame_layout.addWidget(label, alignment=Qt.AlignTop)

        # ====== EDIT PROFILE BUTTON ======

        editprofile_button=QPushButton("Edit Profile")
        gobackbutton_si.clicked.connect(lambda: UI_buttons.onClickGBB(self, generalAccWindow))
        editprofile_button.setMaximumSize(80,30)
        editprofile_button.setStyleSheet(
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

        background_frame_layout.addWidget(editprofile_button)




        

        


        
"""
if __name__ == "__main__":
    app = QApplication(sys.argv)   # create the app instance
    #generalAccWindow=AccountGeneral()
    window = DisplayDriverProfile()       # create your window (the class) and pass generalAccWindow as an argument
    window.show()                  # make it visible
    sys.exit(app.exec_())          # run event loop until window closed
    """