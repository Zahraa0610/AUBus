from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout,QHBoxLayout ,QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame, QSpacerItem, QGraphicsDropShadowEffect
import socket
import json
import AccountGeneral
import threading


class Client():

    def __init__(self):
        self.client=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_address=(socket.gethostbyname('localhost'), 5008)
        self.client.connect(server_address)
        self._alive = True
        self._last_reply = None 
        self.textwidget=None
        self._listener = threading.Thread(target=self._listen_loop, daemon=True)
        self._listener.start()

    def onsigninbuttonclick(self,email,password,label,SignInWindow):        
        message={'Purpose':'Client is signing in','Email': f'{email}','Password':f'{password}'}
        print(message)
        
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))
        response=self.client.recv(1024)
        response=response.decode('utf-8')
        print(response)

        if response=="Information correct":
            print("yay!")
            label.setText("You have signed in successfully!")
            SignInWindow.hide()
            self.account=AccountGeneral.AccountGeneral(self,email)
            self.account.show()
            print("in general account window")

            #openaccount(entryboxemail_1.text(),entryboxpassword_1.text())
            
        else:
            label.setText("Password incorrect. Try again.")
            #onsigninbuttonclick(client, email, password) 
            

    
    def onregisterbuttonclick(self, password, confirm, email, label, RegisterWindow, FirstLogInWindow):

        print("Step Two: Information entered, REGISTER button clicked.")

        if password!=confirm:
            label.setText("Password mismatch, try again")
            print("Password entered was incorrect")

        else:
            message={'Purpose':'Client is registering','Email' : f'{email}','Password':f'{password}'}
            message=json.dumps(message)
            self.client.send(message.encode('utf-8'))
            print("Message sent")
            response=self.client.recv(1024).decode('utf-8')
            if response=="All good!":
                label.setText("You have made an account successfully!")
                #client.close()
                print("Account made")
                RegisterWindow.hide()
                FirstLogInWindow.show()
            else:                
                label.setText(response)

    def send_message(self, text, emailofR, textwidget):
        message={'Purpose': 'Chat', 'Reciever email':f'{emailofR}', 'Message':f'{text}'}
        self.textwidget=textwidget
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))

    def _listen_loop(self):

        while self._alive:
            message = self.client.recv(1024).decode('utf-8')

            try:
                message=json.loads(message)
            except json.JSONDecodeError:
                self._last_reply = text
                continue

            if message['Purpose'] == 'Chat' and message['Action']=='Recieve':
                self.textwidget.setText(message['Message'])




    def onPassengerDoneButtonClick(setupwindow,self,email,name,lastname,area,aboutme):
        print("done button has been clicked")
        message={'Purpose':'Account set up','Email': f'{email}', 'Name':f'{name}', 'Last name':f'{lastname}', 'Area':f'{area}', 'About me':f'{aboutme}', 'Driver':'No'}
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))
        setupwindow.hide()
        self.account=AccountGeneral.AccountGeneral(self,email)
        self.account.show()


    def updateSchedule(self,email, schedule):
        message=schedule
        message['Purpose']='Edit schedule'
        message['Email']=f'{email}'
        print(message)
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))



    def onDriverDoneButtonClick(setupwindow,self,email,name,lastname,area,aboutme):
        message={'Purpose':'Account set up', 'Email': f'{email}', 'Name':f'{name}', 'Last name':f'{lastname}', 'Area':f'{area}', 'About me':f'{aboutme}', 'Driver':'Yes'}
        message=json.dumps(message)
        print(message)
        self.client.send(message.encode('utf-8'))
        setupwindow.hide()
        self.account=AccountGeneral.AccountGeneral(self,email)
        self.account.show()


    def request_first_name(self,email):

        message={'Purpose':'Request', 'Request type':'First name', 'Email':f'{email}'}
        print("Email in main client:", email)
        message=json.dumps(message)
        print(message)
        self.client.send(message.encode('utf-8'))
        first_name=self.client.recv(1024)
        return first_name

    def request_last_name(self, email):

        message={'Purpose':'Request', 'Request type':'Last name', 'Email':f'{email}'}
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))
        last_name=self.client.recv(1024)
        return last_name

    def request_area(self,email):
        message={'Purpose':'Request', 'Request type':'Area', 'Email':f'{email}'}
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))
        area=self.client.recv(1024)
        return area

    def request_about_me(self,email):
        message={'Purpose':'Request', 'Request type':'About me', 'Email':f'{email}'}
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))
        aboutme=self.client.recv(1024)
        return aboutme

    def request_is_driver(self,email):
        message={'Purpose':'Request', 'Request type':'isdriver', 'Email':f'{email}'}
        print("Message to be sent: ", message)
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))
        isdriver=self.client.recv(1024).decode('utf-8')
        if isdriver=="Is a driver":
            print(email, "is a driver")
            return True
        print(email, "is not a driver")
        return False

    def request_schedule(self,email):
        message={'Purpose':'Request', 'Request type':'Schedule', 'Email':f'{email}'}
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))
        schedule=self.client.recv(1024)
        return schedule

    def request_rating(self,email):
        message={'Purpose': 'Request', 'Request type': 'Rating', 'Email':f'{email}'}
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))
        rating=self.client.recv(1024)
        return rating
    
    def change_to_driver(self, email):
        message={'Purpose': 'Change to driver', 'Email':f'{email}'}
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))
        worked=self.client.recv(1024)
        print(worked)

    def onNewDriverDoneButtonClick(setupwindow,self,email,aboutme):
        message={'Purpose':'New driver acc set up', 'Email': f'{email}', 'About me':f'{aboutme}', 'Driver':'Yes'}
        message=json.dumps(message)
        print(message)
        self.client.send(message.encode('utf-8'))
        setupwindow.hide()
        self.account=AccountGeneral.AccountGeneral(self,email)
        self.account.show()
