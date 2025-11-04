import socket
import threading
import sqlite3
import json

server=socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((socket.gethostbyname(socket.gethostname()), 9999))

server.listen()

db=sqlite3.connect('aubus_database', check_same_thread=False)
cursor=db.cursor()
#cursor.execute("""CREATE TABLE users (Email TEXT NOT NULL, Password TEXT NOT NULL)""") #in this table we store emails and passwords
#cursor.execute("""CREATE TABLE usersbyname(Email TEXT NOT NULL, FirstName TEXT NOT NULL, LastName TEXT NOT NULL)""") #in this table we're mapping emails to real names
#db.commit()
#db.close()

def print_table(cursor, table_name):
    """
    Prints the contents of a table with column names.
    
    :param cursor: sqlite3 cursor object
    :param table_name: name of the table to print
    """
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    columns = [description[0] for description in cursor.description]

    # Print column names
    print(f"\nTable: {table_name}")
    print(" | ".join(columns))
    print("-" * (len(" | ".join(columns)) + 5))

    # Print rows
    for row in rows:
        print(" | ".join(str(item) for item in row))



def handle_client(conn, addr):

    while True:
        db=sqlite3.connect('aubus_database', check_same_thread=False)
        cursor=db.cursor()

        message=conn.recv(1024)
        message=json.loads(message)
        print(message)
        print(message['Purpose'])

        print_table(cursor,"users")

        if message['Purpose']=='Client is signing in':
            print("client is signing in")
            a=f'{message['Email']}'
            b=f'{message['Password']}'
            value_to_search=a
            print(a)
            print(b)
            cursor.execute("""SELECT Password FROM users WHERE Email = :val""", {"val": value_to_search})
            realpassword=cursor.fetchone()
            print(realpassword)
            if realpassword!=None:
                realpassword=realpassword[0]
            print(realpassword)
            print(b)

            if realpassword==b:
                conn.send("Information correct".encode('utf-8'))
                print("correct info detected")
                db.close()
            else:
                conn.send(("Password incorrect!").encode('utf-8'))


        elif message['Purpose']=='Client is registering':
            a=f'{message['Email']}'
            b=f'{message['Password']}'
            cursor.execute("INSERT INTO users values(?, ?)", (a, b))
            db.commit()
            print_table(cursor, "users")

        elif message['Purpose']=='Client is setting up account':
            a=f'{message['Email']}' #the email
            b=f'{message['Name']}'
            c=f'{message['LastName']}'
            print(a,b,c)
            cursor.execute("INSERT INTO usersbyname values(?,?,?)",(a,b,c))
            db.commit()
            print_table(cursor,"usersbyname")
            print("values saved")
            print("set up done")

        elif message['Purpose']=='Fetch name':
            #db=sqlite3.connect('aubus_database', check_same_thread=False)
            cursor.execute("""SELECT FirstName FROM usersbyname WHERE Email = :val""", {"val": message['Email']})
            answer=cursor.fetchone()
            conn.send(answer[0].encode('utf-8'))
        
    db.close()


while True:
    conn, addr=server.accept()
    thread=threading.Thread(target = handle_client, args=(conn,addr))
    thread.start()