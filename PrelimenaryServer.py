import socket
import threading
import sqlite3
import json
import peer_to_peer

server=socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((socket.gethostbyname('localhost'), 5008))

server.listen()

connected={} #will store values of the form email-->socket
connected_drivers={} #stores online drivers so they can receive and send notifications
                     #and repond to requests

db=sqlite3.connect('aubus_database', check_same_thread=False)
cursor=db.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    booking_id      TEXT PRIMARY KEY,
    ride_id         TEXT,
    driver_email    TEXT NOT NULL,
    passenger_email TEXT NOT NULL,
    origin          TEXT NOT NULL,
    destination     TEXT NOT NULL,
    date            TEXT NOT NULL,
    time            TEXT NOT NULL,
    status          TEXT NOT NULL
)
""")
db.commit()

#initial creation of tables
#cursor.execute("""CREATE TABLE users (Email TEXT NOT NULL, Password TEXT NOT NULL)""") #in this table we store emails and passwords
#cursor.execute("""CREATE TABLE usersbyname(Email TEXT NOT NULL, FirstName TEXT NOT NULL, LastName TEXT NOT NULL)""") #in this table we're mapping emails to real names
#cursor.execute("""CREATE TABLE drivers(Email TEXT NOT NULL, FirstName TEXT NOT NULL, LastName TEXT NOT NULL)""")
#cursor.execute("""CREATE TABLE driverschedules(Email TEXT NOT NULL, MondayArrival TEXT NOT NULL, MondayDeparture TEXT NOT NULL, TuesdayArrival TEXT NOT NULL, TuesdayDeparture TEXT NOT NULL, WednesdayArrival TEXT NOT NULL, WednesdayDeparture TEXT NOT NULL, ThursdayArrival TEXT NOT NULL, ThursdayDeparture TEXT NOT NULL, FridayArrival TEXT NOT NULL, FridayDeparture TEXT NOT NULL)""")
#cursor.execute("""CREATE TABLE accountinfo(Email TEXT NOT NULL, Area TEXT NOT NULL, AboutMe TEXT NOT NULL)""")
#cursor.execute("""CREATE TABLE rides(rideID TEXT NOT NULL, Driver TEXT NOT NULL, Passenger TEXT NOT NULL)""")
#cursor.execute("""CREATE TABLE rating(email TEXT NOT NULL, averagerating float)""")
#cursor.execute("""CREATE TABLE ratingsbypeer(email TEXT NOT NULL, peer_email TEXT NOT NULL ,rating integer)""")
#cursor.execute("""CREATE TABLE XP(email TEXT NOT NULL, XP integer)""")


#db.commit()
#db.close()


def handle_client(conn, addr):

    while True:
        db = sqlite3.connect('aubus_database', check_same_thread=False)
        cursor = db.cursor()

        try:
            raw = conn.recv(1024)
        except ConnectionResetError:
            print("Client forcibly closed connection:", addr)
            break

        if not raw:
            # client closed socket cleanly
            print("Client disconnected:", addr)
            break

        try:
            message = json.loads(raw.decode('utf-8'))
        except json.JSONDecodeError:
            print("Got invalid JSON from", addr, ":", raw)
            break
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
                connected[f'{a}']=conn
                # Check if this user is a driver; if yes, add to connected_drivers table
                cursor.execute(f"""SELECT exists(SELECT 1 FROM drivers WHERE Email = '{a}')""")
                is_driver = cursor.fetchone()[0]
                print(a, is_driver)
                if is_driver == 1:
                    print("Adding driver to connected drivers.")
                    connected_drivers[f'{a}'] = conn


            else:
                conn.send(("Password incorrect!").encode('utf-8'))


        elif message['Purpose']=='Client is registering':
            a=f'{message['Email']}'
            if a[5:18]!="@mail.aub.edu":
                print(a[5:18])
                conn.send("Invalid email! Please enter an AUB email.".encode('utf-8'))
            else:
                conn.send("All good!".encode('utf-8'))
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
            cursor.execute("""INSERT INTO ratings (Email, rating) values(?, ?)""", (a,0))
            print("inserted account info")
            if message['Driver']=='Yes':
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

            elif message['Request type']=='Area':
                cursor.execute("""SELECT Area FROM accountinfo WHERE Email = :val""", {"val": message['Email']})
                answer=cursor.fetchone()
                conn.send(answer[0].encode('utf-8'))

            elif message['Request type']=='About me':
                cursor.execute("""SELECT AboutMe FROM accountinfo WHERE Email = :val""", {"val": message['Email']})
                answer=cursor.fetchone()
                print("About me is:", answer[0])
                conn.send(answer[0].encode('utf-8'))

            elif message['Request type']=='isdriver':
                cursor.execute(f"""SELECT exists(SELECT 1 FROM drivers WHERE Email = '{message['Email']}')""")
                answer=cursor.fetchone()
                print("Response to exists query: ", answer[0])
                if answer[0]==1:
                    conn.send("Is a driver".encode('utf-8'))
                    print("Sent 'Is a driver'")
                else:
                    conn.send("Not a driver".encode('utf-8'))
                    print("Sent 'Not a driver'")

                    
            elif message['Request type']=='Schedule':
                cursor.execute("""SELECT * FROM driverschedules WHERE Email = :val""", {"val": message['Email']})
                answer=cursor.fetchall()
                print(answer)
                response={'Monday Arrival':answer[0][1],'Monday Departure':answer[0][2],'Tuesday Arrival':answer[0][3],'Tuesday Departure':answer[0][4],'Wednesday Arrival':answer[0][5],'Wednesday Departure':answer[0][6],'Thrusday Arrival':answer[0][7],'Thursday Departure':answer[0][8],'Friday Arrival':answer[0][9],'Friday Departure':answer[0][10]}
                print(response)
                response=json.dumps(response)
                conn.send(response.encode('utf-8'))


            elif message['Request type']=='Rating':
                cursor.execute("""SELECT rating FROM ratings WHERE Email = :val""", {"val": message['Email']})
                answer=cursor.fetchone()
                print("Rating fetched from table", answer)
                conn.send(str(answer[0]).encode('utf-8'))


        elif message["Purpose"] == "DriverAcceptRide":
            booking_id = message.get("booking_id", "")
            driver_email = message.get("driver_email", "")
            
            print(f"Driver {driver_email} accepted booking {booking_id}")
            
            cursor.execute("""
                UPDATE bookings
                SET status = 'accepted'
                WHERE booking_id = :booking_ID AND driver_email = :email
            """, {"booking_ID": booking_id, "email": driver_email})
            
            db.commit()
            
            reply = {"ok": True, "message": "Ride accepted"}
            conn.send(json.dumps(reply).encode("utf-8"))

        elif message["Purpose"] == "DriverRejectRide":
            booking_id = message.get("booking_id", "")
            driver_email = message.get("driver_email", "")
            
            print(f"Driver {driver_email} rejected booking {booking_id}")
            
            cursor.execute("""
                UPDATE bookings
                SET status = 'rejected'
                WHERE booking_id = :booking_ID AND driver_email = :email
            """, {"booking_ID": booking_id, "email": driver_email})
            
            db.commit()
            
            reply = {"ok": True, "message": "Ride rejected"}
            conn.send(json.dumps(reply).encode("utf-8"))

        elif message['Purpose']=='Edit schedule':

            print("Editing schedule")
            print(message['Monday'][0], message['Monday'][1],
                    message['Tuesday'][0], message['Tuesday'][1],
                    message['Wednesday'][0], message['Wednesday'][1],
                    message['Thursday'][0], message['Thursday'][1],
                    message['Friday'][0], message['Friday'][1])
            try: 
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
                db.commit()
            except Exception as e:
                print("Error:", e)
            print("Schedule in database")
            db.commit()

        elif message['Purpose']=='Change to driver':
            a=message['Email']
            cursor.execute("""SELECT FirstName FROM usersbyname WHERE Email = :val""", {"val": message['Email']})
            b=cursor.fetchone()
            cursor.execute("""SELECT LastName FROM usersbyname WHERE Email = :val""", {"val": message['Email']})
            c=cursor.fetchone()
            print(a,b[0],c[0])
            try:
                cursor.execute("""INSERT INTO drivers(Email, FirstName, LastName) VALUES(?, ?, ?)""", (a,b[0],c[0]))
            except Exception as e:
                print("Error inserting:", e)

            conn.send("Inserted!".encode('utf-8'))
            db.commit()

        elif message['Purpose']=='New driver acc set up':
            a=message['Email']
            b=message['About me']
            cursor.execute("""UPDATE accountinfo SET aboutme =:val WHERE Email=:email""", {"val":b, "email":a})
            db.commit()

        elif message["Purpose"] == "SearchForRide":
            print("Passenger ride request received:", message)

            origin = message.get("origin", "")
            destination = message.get("destination", "")
            time_from = message.get("time_from", "")
            time_to = message.get("time_to", "")
            min_rating = float(message.get("min_rating", 0))
            driver_first_name = message.get("driver_first_name", "").strip()
            date = message.get("date", "")
            direction = message.get("Direction", "Any")
            passenger_email = message.get("passenger_email", "")

            # 1) fetch all drivers with their rating + area
            cursor.execute("""
                SELECT d.Email,
                       d.FirstName,
                       COALESCE(r.rating, 0) AS rating,
                       COALESCE(a.Area, '')  AS area
                FROM drivers d
                LEFT JOIN ratings     r ON r.Email = d.Email
                LEFT JOIN accountinfo a ON a.Email = d.Email
            """)
            rows = cursor.fetchall()

            import uuid

            matches = []
            notified_drivers=[]

            for driver_email, first_name, rating, area in rows:
                # --- filter by min rating ---
                if rating < min_rating:
                    continue

                # --- filter by driver first name if provided (exact, case-insensitive) ---
                if driver_first_name and first_name.lower() != driver_first_name.lower():
                    continue

                # --- simple area filter based on direction ---
                if direction == "FromAUB":
                    # driver lives near destination
                    if area and area.lower() != destination.lower():
                        continue
                elif direction == "ToAUB":
                    # driver lives near origin
                    if area and area.lower() != origin.lower():
                        continue
                else:
                    # "Any" → no area filter
                    pass

                matches.append((driver_email, first_name, rating))

            print("Matched drivers:", matches)

            # 2) For each matching driver, create a booking row
            for driver_email, first_name, rating in matches:
                booking_id = "B" + uuid.uuid4().hex[:6].upper()
                ride_id = "R_" + booking_id
                ride_time = time_from or "08:00"   # simple choice for now

                cursor.execute("""
                    INSERT INTO bookings (
                        booking_id, ride_id, driver_email, passenger_email,
                        origin, destination, date, time, status
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    booking_id,
                    ride_id,
                    driver_email,
                    passenger_email,
                    origin,
                    destination,
                    date,
                    ride_time,
                    "pending"
                ))

                # Send notification to driver if they're online
                cursor.execute("""SELECT FirstName FROM usersbyname WHERE Email = :val""", {"val": passenger_email})
                passenger_firstName = cursor.fetchone()
                passenger_firstName = passenger_firstName[0] if passenger_firstName else "Unknown"

                cursor.execute("""SELECT LastName FROM usersbyname WHERE Email = :val""", {"val": passenger_email})
                passenger_lastName = cursor.fetchone()
                passenger_lastName = passenger_lastName[0] if passenger_lastName else ""

                cursor.execute("""SELECT rating FROM ratings WHERE Email = :val""", {"val": passenger_email})
                passenger_rating = cursor.fetchone()
                passenger_rating = passenger_rating[0] if passenger_rating else 0

                # Combine names
                passenger_name = f"{passenger_firstName} {passenger_lastName}"

                if driver_email in connected_drivers:
                    try:
                        notification = {
                            "Purpose": "RideRequestNotification",
                            "booking_id": booking_id,
                            "passenger_name": passenger_name,
                            "passenger_rating": passenger_rating,
                            "passenger_email": passenger_email,
                            "origin": origin,
                            "destination": destination,
                            "date": date,
                            "time": ride_time
                        }
                        connected_drivers[driver_email].send(json.dumps(notification).encode('utf-8'))
                        notified_drivers.append(driver_email)
                    except Exception as e:
                        print(f"Failed to notify driver {driver_email}: {e}")

            db.commit()

            reply = {"ok": True}
            conn.send(json.dumps(reply).encode("utf-8"))


        elif message["Purpose"] == "MyBookings":

            if message["Sender"]=="Passenger":
                email = message.get("email", "")
                print("MyBookings requested for", email)

                cursor.execute("""
                    SELECT b.booking_id,
                        b.ride_id,
                        b.origin,
                        b.destination,
                        b.date,
                        b.time,
                        b.status,
                        u.FirstName,
                        COALESCE(r.rating, 0) AS rating,
                        b.driver_email
                    FROM bookings b
                    JOIN drivers    d ON d.Email = b.driver_email
                    JOIN usersbyname u ON u.Email = d.Email
                    LEFT JOIN ratings r ON r.Email = d.Email
                    WHERE b.passenger_email = :email
                """, {"email": email})
                rows = cursor.fetchall()

                bookings = []
                for row in rows:
                    (booking_id, ride_id, origin, destination,
                    date, time_str, status, driver_first_name, driver_rating, driver_email) = row

                    bookings.append({
                        "booking_id": booking_id,
                        "ride_id": ride_id,
                        "status": status,
                        "origin": origin,
                        "destination": destination,
                        "date": date,
                        "time": time_str,
                        "driver_first_name": driver_first_name,
                        "driver_rating": float(driver_rating),
                        "driver_email": driver_email
                        
                    })

                reply = {
                    "ok": True,
                    "bookings": bookings
                }
                conn.send(json.dumps(reply).encode("utf-8"))

            else:
                email = message.get("email", "")
                print("MyBookings requested for", email)

                cursor.execute("""
                    SELECT b.booking_id,
                        b.ride_id,
                        b.origin,
                        b.destination,
                        b.date,
                        b.time,
                        b.status,
                        u.FirstName,
                        COALESCE(r.rating, 0) AS rating,
                        b.passenger_email
                    FROM bookings b
                    JOIN drivers    d ON d.Email = b.driver_email
                    JOIN usersbyname u ON u.Email = d.Email
                    LEFT JOIN ratings r ON r.Email = d.Email
                    WHERE b.driver_email = :email
                """, {"email": email})
                rows = cursor.fetchall()

                bookings = []
                for row in rows:
                    (booking_id, ride_id, origin, destination,
                    date, time_str, status, driver_first_name, driver_rating, passenger_email) = row

                    bookings.append({
                        "booking_id": booking_id,
                        "ride_id": ride_id,
                        "status": status,
                        "origin": origin,
                        "destination": destination,
                        "date": date,
                        "time": time_str,
                        "driver_first_name": driver_first_name,
                        "driver_rating": float(driver_rating),
                        "passenger_email": passenger_email
                        
                    })

                reply = {
                    "ok": True,
                    "bookings": bookings
                }
                conn.send(json.dumps(reply).encode("utf-8"))

        elif message["Purpose"] == "RequestBooking":
            booking_id = message.get("ride_id", "")
            passenger_email = message.get("passenger_email", "")
            print("Passenger", passenger_email, "confirmed booking", booking_id)

            # Set chosen booking to 'confirmed'
            cursor.execute("""
                UPDATE bookings
                SET status = 'confirmed'
                WHERE booking_id = :booking_ID AND passenger_email = :email
            """, {"booking_ID": booking_id, "email": passenger_email})

            # Optionally cancel all other bookings for this passenger
            cursor.execute("""
                UPDATE bookings
                SET status = 'cancelled'
                WHERE passenger_email = :email AND booking_id != :booking_ID
            """, {"email": passenger_email, "booking_ID": booking_id})

            db.commit()

            reply = {
                "ok": True,
                "BookingId": booking_id,
            }
            conn.send(json.dumps(reply).encode("utf-8"))

        
        elif message["Purpose"] == "ChatPeerInfo":
            # Passenger sends the driver's email in "Email"
            driver_email=message.get("driver_email")
            print("ChatPeerInfo requested for driver:", driver_email)

            if not driver_email:
                conn.send(json.dumps({"ok": False, "error": "No driver email"}).encode("utf-8"))
                continue

            driver_sock = connected.get(driver_email)
            if not driver_sock:
                conn.send(json.dumps({"ok": False, "error": "Driver not online"}).encode("utf-8"))
                continue

            driver_ip, _ = driver_sock.getpeername()
            print("Driver", driver_email, "has IP", driver_ip)

            reply = {
                "ok": True,
                "peer_ip": driver_ip,
                "driver_email": driver_email,
            }
            conn.send(json.dumps(reply).encode("utf-8"))

        elif message['Purpose']=='Rating':

            a=message['Email']
            cursor.execute("""SELECT Password FROM rating WHERE Email = :val""", {"val": a})           
            b=cursor.fetchone()
            c=(b+int(message['Rating']))/2
            d=message['Peer email']
            cursor.execute("INSERT INTO rating values(?,?)",(a,c))
            cursor.execute("""INSERT INTO ratingsbypeer values(?,?)""",(a,d,b))








            

    db.commit()
    db.close()


while True:
    #print_table(cursor, "users")
    #print_table(cursor, "usersbyname")
    conn, addr=server.accept()
    thread=threading.Thread(target = handle_client, args=(conn,addr))
    thread.start()


