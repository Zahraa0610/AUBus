import socket
import json


class Client():

    def __init__(self):
        self.client=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_address=(socket.gethostbyname(socket.gethostname()), 9999)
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
            #openaccount(entryboxemail_1.text(),entryboxpassword_1.text())
            
        else:
            label_si_4.setText("Password incorrect. Try again.")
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

    def onDoneButtonClick(FirstLogInWindow,email,name,lastname):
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
            #openaccount(email)
            
            print("Account being opened")

    def setEmail(self, email):
        self.email=email

    def getEmail(self):
        return self.email

    def setPassword(self,password):
        self.password=password
    
    def getPassword(self):
        return self.password

    def setSIW(self, SignInWindow):
        self.SignInWindow=SignInWindow

    