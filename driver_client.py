from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QSizePolicy #this is to help me resize the frames or keep them fixed no matter the user's window size
import sys
from RatingStars import RatingStars


class DriverProfile(QWidget):#QWidget inside to indicate that it's a widget

    def __init__(self):#key to be able to reach the uer's info
        super().__init__() # default constructor
        
        # ====== MAIN WINDOW ======

        self.setWindowTitle("Driver Profile Page")#title of the main window
        self.mainLayout=QVBoxLayout() #layout of how the main window
        self.mainLayout.setContentsMargins(0, 0, 0, 0)#removes empty spacing at edges
        self.setLayout(self.mainLayout)


        # ====== BACKGROUND FRAME ====== (the colored pink background of the whole screen)

        background_frame=QFrame() #this is the main frame(the colored background)
        background_frame_layout=QVBoxLayout()#layout of main frame, i need three other frames stacked vertically inside this
        background_frame.setLayout(background_frame_layout)
        self.mainLayout.addWidget(background_frame)#putting the frame in the main window
        background_frame.setStyleSheet("""

                QFrame{

                    background-color:#fadad9;
                    padding:10px;


                }

                """)
        #background_frame_layout.setContentsMargins(25, 25, 25, 25)

        # ====== FIRST FRAME (name, rating, pfp, about me) ======

        frame1=QFrame() #this is the first frame (horizontal one at the top)
        frame1_layout=QHBoxLayout() #horizontal bec it has the pfp then on its right is the name, rating, and abt me
        frame1.setLayout(frame1_layout)
        #frame1_layout.setContentsMargins(35, 15, 0, 15) #margins for frame 1
        frame1.setStyleSheet("""

                QFrame{

                    background-color:#f3c3c5;
                    border-radius:20px;
                    padding:10px;


                }

                """)

        #frame1.setFixedHeight(200) 
        #frame1.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed) #this makes the frame expand horizontally to the ends of the screen
                                                                        #no matter the user's window size, but stays fixed vertically
        background_frame_layout.addWidget(frame1,alignment=Qt.AlignTop) #this keeps the first frame glued to the top

        
        # ====== PFP FRAME ======

        pfp_frame=QFrame() #frame replacing pfp for now
        pfp_frame.setFixedSize(150,150)
        pfp_frame.setStyleSheet("""
            QFrame{
                background-color:#ce6f79;
                border-radius: 75px;  /*half the width and height to make it a circle*/
                                }
            """)
        frame1_layout.addWidget(pfp_frame)
        frame1_layout.addSpacing(25)
        


        # ====== THE NAME LABEL ======

        name_label=QLabel("Driver's name") #name label
        name_label.setFont(QFont("Times New Roman", 15))
        #name_label.setText(get_name(email)) <--- replace "driver's name" in the line above with this


        # ====== NAME + STARS ======

        name_stars_frame=QFrame()
        name_stars_layout=QHBoxLayout()
        name_stars_frame.setLayout(name_stars_layout)
        name_stars_layout.setContentsMargins(0, 0, 0, 0)
        name_stars_layout.setSpacing(8)

        name_stars_layout.addWidget(name_label)


        # ====== NAME, STARS, AND ABT ME FRAME ======

        info_frame=QFrame()
        info_frame_layout=QVBoxLayout()
        info_frame.setLayout(info_frame_layout)

        #info_frame_layout.setContentsMargins(15, 15, 15, 15)
        info_frame.setStyleSheet("""
            QFrame{
                background-color:#e0959c;
                border-radius: 27px;  /*half the width and height to make it a circle*/
                                }
            """)
        info_frame_layout.addWidget(name_stars_frame, alignment=Qt.AlignTop)
        frame1_layout.addWidget(info_frame, alignment=Qt.AlignVCenter | Qt.AlignLeft)


        # ====== RATING STARS ======

        # Add the rating stars (example with 4.5 rating)
        driver_rating = 2.75  # This would come from your database/user data
        stars = RatingStars(driver_rating, max_stars=5, star_size=22, color="#c65c69")
        name_stars_layout.addWidget(stars)
        name_stars_layout.addStretch()  # Push everything to the left


if __name__ == "__main__":
    app = QApplication(sys.argv)   # create the app instance
    window = DriverProfile()       # create your window (the class)
    window.show()                  # make it visible
    sys.exit(app.exec_())          # run event loop until window closed
    