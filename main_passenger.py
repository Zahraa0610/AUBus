import sys
from PyQt5.QtWidgets import QApplication
from passenger_client import NetworkClient
from passenger_page import passenger_page

def main():
    app = QApplication(sys.argv)

    # If your server is running on localhost:5008 this will connect.
    # Otherwise wrap in try/except (below) to still launch the UI.
    client = NetworkClient(host="localhost", port=5008)

    win = passenger_page(user_email="zjj01@mail.aub.edu.lb", client=client)
    win.show()

    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
