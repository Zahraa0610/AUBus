import json
import AccountSetUp

def onregisterbuttonclick(client, password, confirm, email, label, RegisterWindow, FirstLogInWindow):

    print("Step Two: Information entered, REGISTER button clicked.")

    if password!=confirm:
        label_r_4.setText("Password mismatch, try again")
        print("Password entered was incorrect")

    else:
        message={'Purpose':'Client is registering','Email' : f'{email}','Password':f'{password}'}
        message=json.dumps(message)
        client.send(message.encode('utf-8'))
        print("Message sent")
        label.setText("You have made an account successfully!")
        #client.close()
        print("Account made")
        RegisterWindow.hide()
        AccountSetUp.FirstLogIn(FirstLogInWindow, email)