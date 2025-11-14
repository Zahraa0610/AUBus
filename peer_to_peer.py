import socket
import threading
import MainClient

    
class Peer2Peer():

    def __init__(self, client, reciever):

        self.client=client
        self.reciever=reciever
        #self.ip, self.port = client.getsockname()
        #self.r_ip, self.r_port=reciever.getsockname()

        #self.otherClient_ServerPort=client.gethostbyname()
        #self.serverPORT=reciever.gethostbyname()
        #how do i get the port number of the socket
        

    def handle_client():
        t2 = threading.Thread(target=self.serverSide, daemon=True)
        t2.start()
        t1 = threading.Thread(target=self.clientSide, daemon=True)
        t1.start()
        t1.join()

    
    #we recieve from here
    def serverSide():
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind((self.IP, self.serverPORT))
        server.listen()

        while True:
            connection,address = server.accept()
            message=connection.recv(1024).decode("utf-8")
            connection.sendall("0".encode("utf-8"))

            #if ride ended connection ends


        server.close()
            

            
    #and we send from here
    def clientSide(message):
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((self.IP, self.otherClient_ServerPort))

        while True:
            message = input("What message would you like to send to Client 1? ")
            client.sendall(message.encode("utf-8"))

            reply = client.recv(1024).decode("utf-8")
            

        client.close()
        
        
        


