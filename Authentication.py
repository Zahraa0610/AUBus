import json
import socket

def onsigninbuttonclick(client, email, password):

    message={'Purpose':'Client is signing in','Email:': f'{email}','Password':f'{password}'}
    message=json.dumps(message)
    client.send(message.encode('utf-8'))
    response=client.recv(1024)
    response=response.decode('utf-8')

    if response=="Information correct":
        label_si_4.setText("You have signed in successfully!")
        SignInWindow.hide()
        #openaccount(entryboxemail_1.text(),entryboxpassword_1.text())
        
    else:
        label_si_4.setText("Password incorrect. Try again.")
        #onsigninbuttonclick(client, email, password)