import socket
import json
import AccountGeneral
import User


class Client():

    def __init__(self):
        self.client=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_address=(socket.gethostbyname('localhost'), 5008)
        self.client.connect(server_address)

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
            self.label_si_4.setText("Password incorrect. Try again.")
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
            label.setText("You have made an account successfully!")
            #client.close()
            print("Account made")
            RegisterWindow.hide()
            FirstLogInWindow.show()

    def onPassengerDoneButtonClick(self,FirstLogInWindow,email,name,lastname):
        print("done button has been clicked")
        message={'Purpose':'Client is setting up account','Email':f'{email}', 'Name':f'{name}', 'LastName':f'{lastname}'}
        message=json.dumps(message)
        try:
            self.client.send(message.encode('utf-8'))
            print("Message sent:", message)
        except Exception as e:
            print("Error sending message:", e)
        finally:
            FirstLogInWindow.hide()
            self.account.show()
            
            print("Account being opened")

    def updateSchedule(self,email, schedule):
        message=schedule
        message['Purpose']='Edit schedule'
        message['Email']=f'{email}'
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))



    def onDriverDoneButtonClick(self,email,name,lastname,area,aboutme):
        message={'Purpose':'Account set up', 'Email': f'{email}', 'Name':f'{name}', 'Last name':f'{lastname}', 'Area':f'{area}', 'About me':f'{aboutme}', 'Driver':'Yes'}
        message=json.dumps(message)
        print(message)
        self.client.send(message.encode('utf-8'))

    def request_first_name(self,email):

        message={'Purpose':'Request', 'Request type':'First name', 'Email':f'{email}'}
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


    