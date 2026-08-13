from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout,QHBoxLayout ,QLineEdit, QTextEdit, QPushButton, QComboBox, QSpinBox, QTabWidget, QFrame, QSpacerItem, QGraphicsDropShadowEffect
from PyQt5.QtCore import QMetaObject, Qt, Q_ARG
import socket
import json
import AccountGeneral
import threading
from NotificationsFrame import NotificationsWidget
from NotificationsFrame import NotificationItem

class Client():

    def __init__(self):
        self.client=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_address=(socket.gethostbyname('localhost'), 5008)
        self.client.connect(server_address)
        self.email=None

        self._alive = True
        self._last_reply = None 
        self.textwidget=None
        self._listener = threading.Thread(target=self._listen_loop, daemon=True)
        self._listener.start()

    def _listen_loop(self):
        while self._alive:
            try:
                data = self.client.recv(1024)
                if not data:
                    print("Server closed connection")
                    break
                
                # Try to parse as JSON
                try:
                    message = json.loads(data.decode('utf-8'))
                    print(f"Received JSON message: {message}")
                    self._handle_server_message(message)
                except json.JSONDecodeError:
                    # Not JSON, it's a simple string response (like "Information correct")
                    response = data.decode('utf-8')
                    print(f"Received string response: {response}")
                    self._last_reply = response
                    
            except Exception as e:
                print(f"Error in listener thread: {e}")
                if self._alive:
                    break
        
        print("Listener thread stopped")

    def _handle_server_message(self, message):
        
        purpose = message.get("Purpose", "")
        
        if purpose == "RideRequestNotification":
            print(f"Received ride request notification from {message.get('passenger_name')}")
            
            if self.notifications_widget:
                self.notifications_widget.add_notification_signal.emit(
                    message["passenger_name"],
                    float(message["passenger_rating"]),
                    message["passenger_email"],
                    message["booking_id"]
                )
                self.notifications_widget.set_ride_details(
                    message["booking_id"],
                    message.get("origin", ""),
                    message.get("destination", ""),
                    message.get("date", ""),
                    message.get("time", ""),
                    message["passenger_email"])
            else:
                print("No notifications widget set!")

####NEW
        elif purpose == "RideConfirmed":
            booking_id = message.get("booking_id", "")
            print(f"Ride confirmed! Booking ID: {booking_id}")
            
            if self.notifications_widget:
                self.notifications_widget.handle_ride_confirmed(booking_id)
            else:
                print("No notifications widget set!")
        
        # Handle ride cancellation
        elif purpose == "RideCancelled":
            booking_id = message.get("booking_id", "")
            reason = message.get("reason", "Ride cancelled")
            print(f"Ride cancelled: {reason} (Booking: {booking_id})")
            
            if self.notifications_widget:
                self.notifications_widget.handle_ride_cancelled(booking_id, reason)
            else:
                print("No notifications widget set!")

###NEW

    def accept_ride(self, booking_id):
        """Driver accepts a ride request"""
        message = {
            "Purpose": "DriverAcceptRide",
            "booking_id": booking_id,
            "driver_email": self.email
        }
        self.client.send(json.dumps(message).encode('utf-8'))
        print(f"✓ Sent accept for booking {booking_id}")

    def reject_ride(self, booking_id):
        """Driver rejects a ride request"""
        message = {
            "Purpose": "DriverRejectRide",
            "booking_id": booking_id,
            "driver_email": self.email
        }
        self.client.send(json.dumps(message).encode('utf-8'))
        print(f"✗ Sent reject for booking {booking_id}")
            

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
            self.email=email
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
                self.email=email
                RegisterWindow.hide()
                FirstLogInWindow.show()
            else:                
                label.setText(response)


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
        schedule=schedule.decode('utf-8')
        print(schedule)
        return schedule

    def request_rating(self,email):
        message={'Purpose': 'Request', 'Request type': 'Rating', 'Email':f'{email}'}
        message=json.dumps(message)
        self.client.send(message.encode('utf-8'))
        rating=self.client.recv(1024)
        return rating


    def request_current_booking_info(self, email):
        # 1) Build request properly (Driver view)
        message = {
            "Purpose": "MyBookings",
            "Sender": "Driver",
            "email": email,   # <<< lowercase to match server
        }
        text = json.dumps(message)
        print(text)
        self.client.send(text.encode("utf-8"))

        # 2) Receive reply from server
        raw = self.client.recv(65536)   # bigger buffer, just in case
        if not raw:
            print("request_current_booking_info: empty reply")
            return None

        try:
            reply = json.loads(raw.decode("utf-8"))
        except json.JSONDecodeError as e:
            print("request_current_booking_info: JSON error:", e)
            print("Raw:", raw)
            return None

        # 3) Expect: {"ok": True, "bookings": [ ... ]}
        if not reply.get("ok", False):
            print("request_current_booking_info: server said not ok:", reply)
            return None

        bookings = reply.get("bookings", [])
        if not bookings:
            print("request_current_booking_info: no bookings for this driver")
            return None

        # For now, pick the latest booking (e.g. last in list)
        current_booking = bookings[-1]

        return current_booking

    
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


    def rating(self, my_email, peer_email, selected):
        parts = selected.split()
        try:
            numeric_rating = float(parts[-1])
        except Exception:
            numeric_rating = 0.0

        payload = {
            "Purpose": "Rating",
            "Email": my_email,
            "Peer email": peer_email,
            "Rating": numeric_rating,
        }

        print("Sending rating payload:", payload)

        json_payload = json.dumps(payload)          # keep dict in `payload`, JSON in `json_payload`
        self.client.send(json_payload.encode('utf-8'))

    def update_profile(self, email, first_name, last_name, about_me):
        """Update user profile information"""
        message = {
            'Purpose': 'UpdateProfile',
            'Email': email,
            'FirstName': first_name,
            'LastName': last_name,
            'AboutMe': about_me
        }
        message = json.dumps(message)
        self.client.send(message.encode('utf-8'))
        response = self.client.recv(1024).decode('utf-8')
        
        if response != "Profile updated":
            raise Exception(response)
