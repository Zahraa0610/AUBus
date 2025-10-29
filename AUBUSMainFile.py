from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import sys
import socket
import json

"""

CLIENT SOCKET DECLARED

"""

client=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((socket.gethostbyname('localhost'), 8007))



"""

APPLICATION

"""

app=QApplication(sys.argv)



"""

FIRST TIME ACCOUNT WINDOW DEFINED BELOW

"""


def onDoneButtonClick(email,name,lastname):
    print("done button has been clicked")
    message={'Purpose':'Client is setting up account','Email':f'{email}', 'Name':f'{name}', 'LastName':f'{lastname}'}
    message=json.dumps(message)
    try:
        client.send(message.encode('utf-8'))
        print("Message sent:", message)
    except Exception as e:
        print("Error sending message:", e)
    finally:
        FirstLogInWindow.hide()
        openaccount(email)
        
        print("Account being opened")



def FirstLogIn(email):

    FirstLogInWindow.show()

    #WIDGETS ON FIRST TIME LOG IN WINDOW

    label_a_1=QLabel()
    label_a_1.setText("Welcome to AUBUS. Fill out the information below: ")
    label_a_1.setFont(QFont("Apple Chancery", 40))

    label_a_name=QLabel("Enter your first name: ")
    entryboxname=QLineEdit()

    label_b_name=QLabel("Enter your last name: ")
    entryboxlastname=QLineEdit()


    #FIRST TIME SET UP ACCOUNT FRAME LAYOUT
    FTFLayout=QVBoxLayout()
    FTFLayout.addWidget(label_a_1)

    #DONE BUTTON
    donebutton=QPushButton("DONE")
    donebutton.clicked.connect(lambda: onDoneButtonClick(email,entryboxname.text(),entryboxlastname.text()))

    #ADDING WIDGETS TO ACCOUNT FRAME LAYOUT
    FTFLayout.addWidget(label_a_1)
    FTFLayout.addWidget(label_a_name)
    FTFLayout.addWidget(entryboxname)
    FTFLayout.addWidget(label_b_name)
    FTFLayout.addWidget(entryboxlastname)
    FTFLayout.addWidget(donebutton)


    #FIRST TIME SET UP ACCOUNT FRAME
    FirstTimeFrame=QFrame()
    FirstTimeFrame.setLayout(FTFLayout)
    FirstTimeFrame.setStyleSheet( """

        QFrame{

            background-color:#fde9df;
            padding:10px;


        }

        """)

    #FIRST TIME LAYOUT
    FirstTimeLayout=QVBoxLayout()
    FirstTimeLayout.addWidget(FirstTimeFrame)

    FirstLogInWindow.setLayout(FirstTimeLayout)


#FIRST TIME LOG IN WINDOW
FirstLogInWindow=QWidget()
FirstLogInWindow.setWindowTitle("Welcome!")
FirstLogInWindow.setGeometry(500,600,600,800)




"""

GENERAL ACCOUNT WINDOW DEFINED BELOW

"""

def get_name(email):
    #client.connect((socket.gethostbyname('localhost'), 8007))
    message={'Purpose':'Fetch name', 'Email':f'{email}'}
    message=json.dumps(message)
    client.send(message.encode('utf-8'))
    response=client.recv(1024)
    response=response.decode('utf-8')
    print(response)
    #client.close()
    return response


def openaccount(email):

    AccountWindow.show()

    #WIDGETS
    label_a_1=QLabel()
    label_a_1.setText("Welcome back, "+get_name(email))
    label_a_1.setFont(QFont("Apple Chancery",60))

    #GENERAL ACCOUNT FRAME LAYOUT
    AFLayout=QVBoxLayout()
    AFLayout.addWidget(label_a_1)

    #GENERAL ACCOUNT FRAME    
    AccountFrame=QFrame()
    AccountFrame.setLayout(AFLayout)
    AccountFrame.setStyleSheet( """

        QFrame{

            background-color:#fde9df;
            padding:10px;


        }

        """)

    #ACCOUNT LAYOUT
    AccountLayout=QVBoxLayout()
    AccountLayout.addWidget(AccountFrame)

    #ACCOUNT WINDOW
    AccountWindow.setLayout(AccountLayout)
    AccountWindow.setWindowTitle("Hello!")
    AccountWindow.setGeometry(500,600,600,800)


AccountWindow=QWidget()



"""

SIGN IN WINDOW DEFINED BELOW

"""

#WIDGETS ON SIGN IN PAGE

#LABELS AND ENTRY BOXES
label_si_1=QLabel("AUB email: ")
label_si_1.setFont(QFont("Courier"))
entryboxemail_1=QLineEdit()

label_si_2=QLabel("Password: ")
label_si_2.setFont(QFont("Courier"))
entryboxpassword_1=QLineEdit()

label_si_4=QLabel(" ")
label_si_4.setFont(QFont("Courier"))

#SIGN IN BUTTON
signinbutton=QPushButton("SIGN IN")
def onsigninbuttonclick():

    message={'Purpose':'Client is signing in','Email:': f'{entryboxemail_1.text()}','Passord':f'{entryboxpassword_1.text()}'}
    message=json.dumps(message)
    client.send(message.encode('utf-8'))
    response=client.recv(1024)
    response=response.decode('utf-8')

    if response=="Information correct":
        label_si_4.setText("You have signed in successfully!")
        SignInWindow.hide()
        client.close()
        openaccount(entryboxemail_1.text(),entryboxpassword_1.text())
        
    else:
        label_si_4.setText("Password incorrect. Try again.")
        onsigninbuttonclick()

signinbutton.clicked.connect(onsigninbuttonclick)
signinbutton.setStyleSheet(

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

#GOBACKBUTTON

gobackbutton_si=QPushButton("<")
def onClickGBBS():
    SignInWindow.hide()
    window.show()
gobackbutton_si.clicked.connect(onClickGBBS)
gobackbutton_si.setMaximumSize(40, 40)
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



#SIGN IN FRAME LAYOUT
layout_si_frame=QVBoxLayout()

#ADDING WIDGETS TO FRAME LAYOUT
layout_si_frame.addWidget(gobackbutton_si)
layout_si_frame.addWidget(label_si_1)
layout_si_frame.addSpacing(2)
layout_si_frame.addWidget(entryboxemail_1)
layout_si_frame.addSpacing(10)
layout_si_frame.addWidget(label_si_2)
layout_si_frame.addSpacing(2)
layout_si_frame.addWidget(entryboxpassword_1)
layout_si_frame.addSpacing(50)
layout_si_frame.addWidget(signinbutton)
layout_si_frame.addSpacing(10)
layout_si_frame.addWidget(label_si_4)

#SIGN IN FRAME
SignInFrame=QFrame()
SignInFrame.setLayout(layout_si_frame)
SignInFrame.setStyleSheet(
    """

    QFrame{

        background-color:#fde9df;
        padding:10px;


    }

    """
)


#SIGN IN LAYOUT
layout_sign_in=QVBoxLayout()
layout_sign_in.addWidget(SignInFrame)

#SIGN IN WINDOW
SignInWindow=QWidget()
SignInWindow.setWindowTitle("Sign in")
SignInWindow.setGeometry(500,600,600,800)
SignInWindow.setLayout(layout_sign_in)





"""

REGISTER WINDOW

"""

#REGISTER BUTTON
def onregisterbuttonclick():

    print("Step Two: Information entered, REGISTER button clicked.")

    if entryboxpassword_2.text()!=entryboxconfirm.text():
        label_r_4.setText("Password mismatch, try again")
        print("Password entered was incorrect")

    else:
        message={'Purpose':'Client is registering','Email' : f'{entryboxemail_2.text()}','Password':f'{entryboxpassword_2.text()}'}
        message=json.dumps(message)
        client.send(message.encode('utf-8'))
        print("Message sent")
        label_r_4.setText("You have made an account successfully!")
        #client.close()
        print("Account made")
        RegisterWindow.hide()
        FirstLogIn(entryboxemail_2.text())

registerbutton=QPushButton("REGISTER")
registerbutton.setStyleSheet(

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
registerbutton.clicked.connect(onregisterbuttonclick)

#GOBACKBUTTON

gobackbutton_r=QPushButton("<")
def onClickGBBR(windowtohide,windowtoshow):
    windowtohide.hide()
    windowtoshow.show()
gobackbutton_r.clicked.connect(onClickGBBR)
gobackbutton_r.setMaximumSize(40, 40)
gobackbutton_r.setStyleSheet(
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

#ENTRY BOXES AND THEIR LABELS
label_r_1=QLabel("Please enter your AUB email: ")
label_r_1.setFont(QFont("Courier"))
entryboxemail_2=QLineEdit()

label_r_2=QLabel("Set password: ")
label_r_2.setFont(QFont("Courier"))
entryboxpassword_2=QLineEdit()

label_r_3=QLabel("Confirm password: ")
label_r_3.setFont(QFont("Courier"))
entryboxconfirm=QLineEdit()

label_r_4=QLabel("...")
label_r_4.setFont(QFont("Courier"))


#LAYOUT OF REGISTER FRAME
layout_reg_frame=QVBoxLayout()

#REGISTER FRAME
RegisterFrame=QFrame() 
RegisterFrame.setLayout(layout_reg_frame)
RegisterFrame.setStyleSheet(
    """

    QFrame{

        background-color:#fde9df;
        padding:10px;


    }

    """
)

#ADDING WIDGETS TO REGISTER FRAME
layout_reg_frame.addWidget(gobackbutton_r)
layout_reg_frame.addWidget(label_r_1)
layout_reg_frame.addWidget(entryboxemail_2)
layout_reg_frame.addSpacing(10)
layout_reg_frame.addWidget(label_r_2)
layout_reg_frame.addWidget(entryboxpassword_2)
layout_reg_frame.addSpacing(10)
layout_reg_frame.addWidget(label_r_3)
layout_reg_frame.addWidget(entryboxconfirm)
layout_reg_frame.addSpacing(10)
layout_reg_frame.addWidget(registerbutton)
layout_reg_frame.addWidget(label_r_4)


#REGISTER LAYOUT
layout_register=QVBoxLayout() 
layout_register.addWidget(RegisterFrame)


#REGISTER WINDOW
RegisterWindow=QWidget()
RegisterWindow.setWindowTitle("Register")
RegisterWindow.setGeometry(500,600,600,800)
RegisterWindow.setLayout(layout_register)






"""

MAIN PAGE CODE

"""

#sign in button
def onSignInClick():
    window.hide()
    SignInWindow.show()
SignInButton=QPushButton("Sign in")
SignInButton.setStyleSheet(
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
SignInButton.setGeometry(200, 150, 10, 40)
SignInButton.clicked.connect(onSignInClick)


#register button
def onRegisterClick():
    window.hide()
    RegisterWindow.show()
    print("Step one: Clicked Register Button")
RegisterButton=QPushButton("Register")
RegisterButton.setStyleSheet(
    """

    QPushButton {
        background-color: lightpink;
        color: black;
    }
    QPushButton:hover {
        background-color: pink;
        color: white;
    }
    QPushButton:pressed {
        background-color: darkpink;
    }
    """
)
RegisterButton.setGeometry(50, 30, 10, 40)
RegisterButton.clicked.connect(onRegisterClick)


#first Label
first_label=QLabel("WELCOME TO AUBUS")
first_label.setAlignment(Qt.AlignCenter)
first_label.setFont(QFont('Times New Roman', 40))

#layout of the top frame
layout_wel_frame=QVBoxLayout() 
layout_wel_frame.addWidget(first_label)

#top frame of the welcome page
WelcomeFrame=QFrame()
WelcomeFrame.setStyleSheet(
        """

            QFrame{
                background-color:#fde9df;
            }
        """
)
WelcomeFrame.setLayout(layout_wel_frame)

#layout of the bottom frame
layout_frame=QVBoxLayout()
layout_frame.addWidget(SignInButton)
layout_frame.addWidget(RegisterButton)

#bottom frame, below welcome frame
first_frame=QFrame()
first_frame.setStyleSheet(
                    """

                        QFrame{
                            background-color:#fde9df;
                        }
                    """
)
first_frame.setLayout(layout_frame)

#layout of the first page
layout_first_page=QVBoxLayout() 
layout_first_page.addWidget(WelcomeFrame)
layout_first_page.addWidget(first_frame)

#first window
window=QWidget()
window.setWindowTitle("Welcome!")
window.setLayout(layout_first_page)
window.setGeometry(500,600,600,800)
window.show()


sys.exit(app.exec_())