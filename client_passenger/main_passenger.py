import sys
from PyQt5.QtWidgets import QApplication
from client_passenger.net.passenger_client import PassengerClient
from client_passenger.net.event_bus import event_bus
from client_passenger.state.session import SESSION
from client_passenger.gui.passenger_page import PassengerPage


def main():
    app= QApplication(sys.arvg)

    client= PassengerClient(host="localhost", port= 5008)
    client.connect()
    client.subscribe()

    SESSION.set_email("zjj01@mail.aub.edu")#tempo 
    SESSION.set_token("zjzj")#tempo 
    client.session= SESSION.token

    window=PassengerPage(client=client, session=SESSION)
    window.show()

    def conn_lost(reason:str):
        print ("connection lost: ", reason)
    
    def conn_restored(info:str):
        print("connection restored: ", info)

    event_bus.connection_lost.connect(conn_lost)
    event_bus.connection_restored.connect(conn_restored)

    sys.exit(app.exec_())

if __name__ == "__main__":
    main() 