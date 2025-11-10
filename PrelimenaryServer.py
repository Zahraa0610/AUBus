import socket
import threading
import sqlite3
import json

server=socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((socket.gethostbyname('localhost'), 5008))

server.listen()

db=sqlite3.connect('aubus_database', check_same_thread=False)
cursor=db.cursor()
#cursor.execute("""CREATE TABLE users (Email TEXT NOT NULL, Password TEXT NOT NULL)""") #in this table we store emails and passwords
#cursor.execute("""CREATE TABLE usersbyname(Email TEXT NOT NULL, FirstName TEXT NOT NULL, LastName TEXT NOT NULL)""") #in this table we're mapping emails to real names
#cursor.execute("""CREATE TABLE drivers(Email TEXT NOT NULL, FirstName TEXT NOT NULL, LastName TEXT NOT NULL)""")
#cursor.execute("""CREATE TABLE driverschedules(Email TEXT NOT NULL, MondayArrival TEXT NOT NULL, MondayDeparture TEXT NOT NULL, TuesdayArrival TEXT NOT NULL, TuesdayDeparture TEXT NOT NULL, WednesdayArrival TEXT NOT NULL, WednesdayDeparture TEXT NOT NULL, ThursdayArrival TEXT NOT NULL, ThursdayDeparture TEXT NOT NULL, FridayArrival TEXT NOT NULL, FridayDeparture TEXT NOT NULL)""")
#cursor.execute("""CREATE TABLE accountinfo(Email TEXT NOT NULL, Area TEXT NOT NULL, AboutMe TEXT NOT NULL)""")
#db.commit()
#db.close()
"""
def print_table(cursor, table_name):
    """
    Prints the contents of a table with column names.
    
    :param cursor: sqlite3 cursor object
    :param table_name: name of the table to print
    """
    #cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    columns = [description[0] for description in cursor.description]

    # Print column names
    print(f"\nTable: {table_name}")
    print(" | ".join(columns))
    print("-" * (len(" | ".join(columns)) + 5))

    # Print rows
    for row in rows:
        print(" | ".join(str(item) for item in row))
"""


def handle_client(conn, addr):

    while True:
        db=sqlite3.connect('aubus_database', check_same_thread=False)
        cursor=db.cursor()

        message=conn.recv(1024)
        message=message.decode('utf-8')
        message=json.loads(message)
        print(message)
        print(message['Purpose'])

        #print_table(cursor,"users")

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
            else:
                conn.send(("Password incorrect!").encode('utf-8'))


        elif message['Purpose']=='Client is registering':
            a=f'{message['Email']}'
            b=f'{message['Password']}'
            cursor.execute("INSERT INTO users values(?, ?)", (a, b))
            db.commit()
            #print_table(cursor, "users")

        elif message['Purpose']=='Account set up':
            a=f'{message['Email']}' #the email
            b=f'{message['Name']}'
            c=f'{message['Last name']}'
            d=f'{message['Area']}'
            e=f'{message['About me']}'
            print(a,b,c,d,e)
            isdriver=f'{message['Driver']}'
            print(a,b,c)
            cursor.execute("INSERT INTO usersbyname values(?,?,?)",(a,b,c))
            print("inserted names")
            cursor.execute("""INSERT INTO accountinfo (Email, Area, AboutMe) values(?, ?, ?)""", (a, d, e))
            print("inserted account info")
            if isdriver=='Yes':
                cursor.execute("""INSERT INTO drivers (Email, FirstName, LastName) values(?, ?, ?)""", (a, b, c))
                print("inserted into drivers")
            db.commit()
            #print_table(cursor,"usersbyname")
            #print_table(cursor,"accountinfo")
            print("values saved")
            print("set up done")

        elif message['Purpose']=='Request':
            
            if message['Request type']=='First name':
                #db=sqlite3.connect('aubus_database', check_same_thread=False)
                print(message)
                cursor.execute("""SELECT FirstName FROM usersbyname WHERE Email = :val""", {"val": message['Email']})
                answer=cursor.fetchone()
                conn.send(answer[0].encode('utf-8'))

            elif message['Request type']=='Last name':
                cursor.execute("""SELECT LastName FROM usersbyname WHERE Email = :val""", {"val": message['Email']})
                answer=cursor.fetchone()
                conn.send(answer[0].encode('utf-8'))

        elif message['Purpose']=='Edit schedule':

            cursor.execute("""
                INSERT INTO driverschedules (
                    Email,
                    MondayArrival, MondayDeparture,
                    TuesdayArrival, TuesdayDeparture,
                    WednesdayArrival, WednesdayDeparture,
                    ThursdayArrival, ThursdayDeparture,
                    FridayArrival, FridayDeparture
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    message['Email'],
                    message['Monday'][0], message['Monday'][1],
                    message['Tuesday'][0], message['Tuesday'][1],
                    message['Wednesday'][0], message['Wednesday'][1],
                    message['Thursday'][0], message['Thursday'][1],
                    message['Friday'][0], message['Friday'][1]
                ))


            #elif ['Purpose']=='Requesting ride':
                #send to all drivers the request, passenger info and passenger IP for peer to peer
                #sends to driver {Purpose: ride request, Passenger info: ........, Time: .........}

    db.commit()        
    db.close()


while True:
    #print_table(cursor, "users")
    #print_table(cursor, "usersbyname")
    conn, addr=server.accept()
    thread=threading.Thread(target = handle_client, args=(conn,addr))
    thread.start()


