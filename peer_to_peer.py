import socket
import threading
import MainClient

    
class Peer2Peer():

    def __init__(self, client, reciever):

        self.IP = "localhost"

        self.otherClient_ServerPort=client
        self.serverPORT=reciever
    
        
        
    def serverSide():
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind((IP,serverPORT))
        
        server.listen()
        while True:
            connection, address = server.accept()
            message = connection.recv(1024).decode('utf-8')
            print(message)

            # Receive the file data
        
            
            #Signal successfully received data
            connection.sendall("0".encode('utf-8'))
        
            connection.close()
            break
        server.close()
            
    def success():
        print("SUCCESS!")
            
    # Send to server of secondClient
    def clientSide():
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((IP,otherClient_ServerPort))
        
        while True:
            message = input(" What message would you like to send to Client 1? ")
            client.sendall(message.encode('utf-8'))
            if int(client.recv(1024).decode('utf-8')) == 0: success()
            else: print("An error occured.")
        

        client.close()
        
        
        


