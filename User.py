import MainClient

class User():

    def __init__(self, email):
        self.email=email

    def get_first_name(self):
        return self.client.request_first_name(email)

    def get_last_name(self):
        return self.client.request_last_name(email)

    def isDriver():
        return self.client.request_is_driver(email)