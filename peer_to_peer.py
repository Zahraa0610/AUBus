import socket
import threading
import MainClient

    
class Peer2Peer():

    def __init__(self, client, reciever, acceptchat):

        self.client=client
        self.reciever=reciever
        self.IP=self.client.getsockname()[0]
        self.serverPort=self.client.getsockname()[1]
        self.client.connect(reciever.getsockname()[0], reciever.getsockname()[1])
        
        t2=threading.Thread(target=self.serverSide, daemon=True)
        t2.start()

        if acceptchat==True:
            t1 = threading.Thread(target=self.clientSide, daemon=True)
            t1.start()
            t1.join()

    
    def sendMessage(self, message):
        self.client.sendall(message.encode("utf-8"))
        reply = self.client.recv(1024).decode("utf-8")
        return reply


    #we recieve from here
    def serverSide(self):
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind((self.IP, self.serverPORT))
        server.listen()

        while True:
            connection,address = server.accept()
            message=connection.recv(1024).decode("utf-8")
            print("Message recieved: ", message)
            connection.sendall("0".encode("utf-8"))

            #if ride ended connection ends


        server.close()
            

            
    #and we send from here
    def clientSide(self, message):


        while True:
            message = input("What message would you like to send to Client 1? ")
            self.client.sendall(message.encode("utf-8"))

            reply = self.client.recv(1024).decode("utf-8")
            print("Reply sent: ", reply)
            

        client.close()
        
        
        


