import AUBUSMainFileOrganized


def FirstLogIn(FirstLogInWindow, email):
    FirstLogInWindow.show()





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
