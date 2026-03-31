import sqlite3

conn = sqlite3.connect("railway.db")
cur = conn.cursor()


cur.execute("""
CREATE TABLE IF NOT EXISTS Passenger (
    Passenger_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT,
    Age INTEGER,
    Gender TEXT,
    Email TEXT
)
""")


cur.execute("""
CREATE TABLE IF NOT EXISTS Train (
    Train_ID INTEGER PRIMARY KEY,
    Train_Name TEXT,
    Source TEXT,
    Destination TEXT,
    Departure_Time TEXT,
    Arrival_Time TEXT
)
""")


cur.execute("""
CREATE TABLE IF NOT EXISTS Ticket (
    Ticket_ID INTEGER PRIMARY KEY,
    Journey_Date TEXT,
    Seat_No INTEGER,
    Status TEXT,
    Passenger_ID INTEGER,
    Train_ID INTEGER
)
""")


cur.execute("""
CREATE TABLE IF NOT EXISTS Payment (
    Payment_ID INTEGER PRIMARY KEY,
    Amount INTEGER,
    Payment_Mode TEXT,
    Payment_Status TEXT,
    Ticket_ID INTEGER
)
""")



cur.execute("INSERT INTO Passenger (Name, Age, Gender, Email) VALUES ('Anshuman', 20, 'Male', 'ansh@gmail.com')")
cur.execute("INSERT INTO Passenger (Name, Age, Gender, Email) VALUES ('Rahul', 25, 'Male', 'rahul@gmail.com')")
cur.execute("INSERT INTO Passenger (Name, Age, Gender, Email) VALUES ('Aryaman', 19, 'Male', 'arya@gmail.com')")
cur.execute("INSERT INTO Passenger (Name, Age, Gender, Email) VALUES ('Vaibhav', 20, 'Male', 'vaibhav@gmail.com')")

cur.execute("INSERT INTO Train VALUES (101, 'Rajdhani Express', 'Delhi', 'Mumbai', '10:00', '18:00')")
cur.execute("INSERT INTO Train VALUES (102, 'Shatabdi Express', 'Chennai', 'Bangalore', '06:00', '12:00')")

cur.execute("INSERT INTO Ticket VALUES (1001, '2026-03-25', 12, 'Booked', 1, 101)")
cur.execute("INSERT INTO Ticket VALUES (1002, '2026-03-26', 25, 'Booked', 2, 102)")

cur.execute("INSERT INTO Payment VALUES (5001, 1200, 'UPI', 'Success', 1001)")
cur.execute("INSERT INTO Payment VALUES (5002, 800, 'Card', 'Success', 1002)")

conn.commit()
conn.close()

print("Database ready ✅")