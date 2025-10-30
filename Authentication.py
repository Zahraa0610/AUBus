import json
import socket

def onsigninbuttonclick(client, email, password,label,SignInWindow):

    message={'Purpose':'Client is signing in','Email': f'{email}','Password':f'{password}'}
    print(message)
    message=json.dumps(message)
    client.send(message.encode('utf-8'))
    response=client.recv(1024)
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