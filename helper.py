import sqlite3

db=sqlite3.connect('aubus_database', check_same_thread=False)
cursor=db.cursor()
#cursor.execute("""CREATE TABLE users (Email TEXT NOT NULL, Password TEXT NOT NULL)""") #in this table we store emails and passwords
#cursor.execute("""CREATE TABLE usersbyname(Email TEXT NOT NULL, FirstName TEXT NOT NULL, LastName TEXT NOT NULL)""") #in this table we're mapping emails to real names
#cursor.execute("""CREATE TABLE drivers(Email TEXT NOT NULL, FirstName TEXT NOT NULL, LastName TEXT NOT NULL)""")
#cursor.execute("""CREATE TABLE driverschedules(Email TEXT NOT NULL, MondayArrival TEXT NOT NULL, MondayDeparture TEXT NOT NULL, TuesdayArrival TEXT NOT NULL, TuesdayDeparture TEXT NOT NULL, WednesdayArrival TEXT NOT NULL, WednesdayDeparture TEXT NOT NULL, ThursdayArrival TEXT NOT NULL, ThursdayDeparture TEXT NOT NULL, FridayArrival TEXT NOT NULL, FridayDeparture TEXT NOT NULL)""")
#cursor.execute("""CREATE TABLE accountinfo(Email TEXT NOT NULL, Area TEXT NOT NULL, AboutMe TEXT NOT NULL)""")
#db.commit()
#db.close()

cursor.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    booking_id      TEXT PRIMARY KEY,
    ride_id         TEXT,
    driver_email    TEXT NOT NULL,
    passenger_email TEXT NOT NULL,
    origin          TEXT NOT NULL,
    destination     TEXT NOT NULL,
    date            TEXT NOT NULL,   -- "YYYY-MM-DD"
    time            TEXT NOT NULL,   -- "HH:MM"
    status          TEXT NOT NULL    -- 'accepted', 'confirmed', 'cancelled','pending'
)
""")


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

print_table(cursor, "users")
print_table(cursor, "usersbyname")
print_table(cursor, "accountinfo")
print_table(cursor, "drivers")
print_table(cursor, "driverschedules")
print_table(cursor, "ratings")
print_table(cursor, "bookings")

# --- TEMP: insert a test driver if not exists ---
email = "driver1@mail.aub.edu"

# users
cursor.execute("""
    INSERT OR IGNORE INTO users (Email, Password)
    VALUES (?, ?)
""", (email, "1111"))

# usersbyname
cursor.execute("""
    INSERT OR IGNORE INTO usersbyname (Email, FirstName, LastName)
    VALUES (?, ?, ?)
""", (email, "Lina", "Haidar"))

# drivers
cursor.execute("""
    INSERT OR IGNORE INTO drivers (Email, FirstName, LastName)
    VALUES (?, ?, ?)
""", (email, "Lina", "Haidar"))

# accountinfo (AREA MUST MATCH YOUR REQUEST DESTINATION)
cursor.execute("""
    INSERT OR IGNORE INTO accountinfo (Email, Area, AboutMe)
    VALUES (?, ?, ?)
""", (email, "Achrafye", "I love driving AUB students")
)

# ratings
cursor.execute("""
    INSERT OR IGNORE INTO ratings (Email, rating)
    VALUES (?, ?)
""", (email, 4))



cursor.execute("DELETE FROM users")

cursor.execute("DELETE FROM usersbyname")
cursor.execute("DELETE FROM accountinfo")
cursor.execute("DELETE FROM drivers")
"""
cursor.execute("DELETE FROM driverschedules")
cursor.execute("DELETE FROM ratings")
"""

"""L=[]
for i in range(7,12):
    L.append(f'{i}:00AM --> {i+1}:00AM')
    if i==12:
        L.append('12:00PM --> 1:00PM')
for j in range(1,8):
    L.append(f'{j}:00PM --> {j+1}:00PM')


print(L)"""

#cursor.execute("""DROP TABLE IF EXISTS usersbyname""")


db.commit()
