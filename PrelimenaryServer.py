import socket
import threading
import sqlite3
import json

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

        print("TYPE OF message:", type(message))
        print("RAW TEXT:", repr(raw.decode('utf-8')))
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
            cursor.execute("""INSERT INTO rating(Email, averagerating) values(?, ?)""", (a,0))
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
            
            if message["Request type"]=="First name":
                #db=sqlite3.connect('aubus_database', check_same_thread=False)
                print("Message from inside request type", message)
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
                conn.send(str(answer).encode('utf-8'))


            elif message['Request type']=='Rating':
                cursor.execute("""SELECT averagerating FROM rating WHERE Email = :val""", {"val": message['Email']})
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
                        print(f"Notification has been sent to {driver_email}")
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

            # 1) Mark the chosen booking as confirmed
            cursor.execute("""
                UPDATE bookings
                SET status = 'confirmed'
                WHERE booking_id = :bid
                  AND passenger_email = :email
            """, {
                "bid": booking_id,
                "email": passenger_email
            })

            # 2) Cancel all other accepted offers for this passenger
            cursor.execute("""
                UPDATE bookings
                SET status = 'cancelled'
                WHERE passenger_email = :email
                  AND booking_id != :bid
                  AND status = 'accepted'
            """, {
                "email": passenger_email,
                "bid": booking_id
            })

            #3) Notify the driver that their ride was confirmed
            cursor.execute("""
                SELECT driver_email FROM bookings 
                WHERE booking_id = :bid
            """, {"bid": booking_id})
            driver_result = cursor.fetchone()

            if driver_result:
                driver_email = driver_result[0]
                
                # Check if driver is online
                if driver_email in connected_drivers:
                    try:
                        confirmation_msg = {
                            "Purpose": "RideConfirmed",
                            "booking_id": booking_id,
                            "passenger_email": passenger_email
                        }
                        connected_drivers[driver_email].send(json.dumps(confirmation_msg).encode('utf-8'))
                        print(f"✅ Sent ride confirmation to driver {driver_email}")
                    except Exception as e:
                        print(f"Failed to notify driver {driver_email}: {e}")
            
            # 4) ✅ Notify all OTHER drivers that their ride was cancelled
            cursor.execute("""
                SELECT driver_email, booking_id 
                FROM bookings 
                WHERE passenger_email = :email 
                AND booking_id != :confirmed_bid
                AND status = 'cancelled'
            """, {"email": passenger_email, "confirmed_bid": booking_id})

            cancelled_drivers = cursor.fetchall()

            for cancelled_driver_email, cancelled_booking_id in cancelled_drivers:
                if cancelled_driver_email in connected_drivers:
                    try:
                        cancellation_msg = {
                            "Purpose": "RideCancelled",
                            "booking_id": cancelled_booking_id,
                            "driver_email": cancelled_driver_email,
                            "reason": "Passenger selected another driver"
                        }
                        connected_drivers[cancelled_driver_email].send(json.dumps(cancellation_msg).encode('utf-8'))
                        print(f"❌ Sent cancellation to driver {cancelled_driver_email}")
                    except Exception as e:
                        print(f"Failed to notify driver {cancelled_driver_email}: {e}")
########################################################################################ABOVE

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


        elif message['Purpose'] == 'Rating':
            print("Rating message:", message)

            email = message.get('Email')
            peer_email = message.get('Peer email')
            try:
                rating_val = float(message.get('Rating', 0))
            except (TypeError, ValueError):
                rating_val = 0.0

            if not email or not peer_email:
                reply = {
                    "Purpose": "RatingUpdated",
                    "ok": False,
                    "error": "Missing Email or Peer email"
                }
                conn.send(json.dumps(reply).encode('utf-8'))
                continue

            # 1) Insert or update this peer's rating
            cursor.execute("""
                SELECT rating FROM ratingsbypeer
                WHERE email = ? AND peer_email = ?
            """, (email, peer_email))
            row = cursor.fetchone()

            if row is None:
                # first time this peer rates this user
                cursor.execute("""
                    INSERT INTO ratingsbypeer (email, peer_email, rating)
                    VALUES (?, ?, ?)
                """, (email, peer_email, rating_val))
            else:
                # update old rating from this same peer
                cursor.execute("""
                    UPDATE ratingsbypeer
                    SET rating = ?
                    WHERE email = ? AND peer_email = ?
                """, (rating_val, email, peer_email))

            # 2) Recompute average rating from all peers
            cursor.execute("""
                SELECT AVG(rating) FROM ratingsbypeer
                WHERE email = ?
            """, (email,))
            row = cursor.fetchone()
            if row and row[0] is not None:
                avg = float(row[0])
            else:
                avg = rating_val  # fallback if something weird

            # 3) Store/overwrite in rating table
            cursor.execute("DELETE FROM rating WHERE Email = ?", (email,))
            cursor.execute(
                "INSERT INTO rating (Email, averagerating) VALUES (?, ?)",
                (email, avg)
            )

            db.commit()

            # 4) Send a small JSON reply so clients don't hang
            reply = {
                "Purpose": "RatingUpdated",
                "ok": True,
                "average": avg,
            }
            conn.send(json.dumps(reply).encode('utf-8'))


        elif message['Purpose'] == 'UpdateProfile':
            email = message.get('Email', '')
            first_name = message.get('FirstName', '')
            last_name = message.get('LastName', '')
            about_me = message.get('AboutMe', '')
            
            print(f"Updating profile for {email}")
            
            try:
                # Update name in usersbyname table
                cursor.execute("""
                    UPDATE usersbyname 
                    SET FirstName = ?, LastName = ?
                    WHERE Email = ?
                """, (first_name, last_name, email))
                
                # Update about me in accountinfo table
                cursor.execute("""
                    UPDATE accountinfo 
                    SET AboutMe = ?
                    WHERE Email = ?
                """, (about_me, email))
                
                db.commit()
                conn.send("Profile updated".encode('utf-8'))
                print(f"Profile updated successfully for {email}")
                
            except Exception as e:
                print(f"Error updating profile: {e}")
                conn.send(f"Error: {str(e)}".encode('utf-8'))

            

    db.commit()
    db.close()


while True:
    #print_table(cursor, "users")
    #print_table(cursor, "usersbyname")
    conn, addr=server.accept()
    thread=threading.Thread(target = handle_client, args=(conn,addr))
    thread.start()


