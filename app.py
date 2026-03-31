from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import time
import re

app = Flask(__name__)
CORS(app)

# ---------------- DB CONNECTION ----------------
def get_connection():
    return sqlite3.connect("railway.db")


# ---------------- HOME ----------------
@app.route("/")
def home():
    return "Railway API Running 🚆"


# ---------------- PASSENGERS ----------------
@app.route("/passengers", methods=["GET"])
def get_passengers():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM Passenger")
    data = cur.fetchall()

    conn.close()
    return jsonify(data)


@app.route("/add_passenger", methods=["POST"])
def add_passenger():
    data = request.json

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO Passenger (Name, Age, Gender, Email)
        VALUES (?, ?, ?, ?)
    """, (
        data.get('name'),
        data.get('age'),
        data.get('gender'),
        data.get('email')
    ))

    conn.commit()
    conn.close()

    return jsonify({"message": "Passenger added"})


@app.route("/delete_passenger/<int:id>", methods=["DELETE"])
def delete_passenger(id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM Ticket WHERE Passenger_ID = ?", (id,))
    cur.execute("DELETE FROM Passenger WHERE Passenger_ID = ?", (id,))

    conn.commit()
    conn.close()

    return jsonify({"message": "Passenger deleted"})


# ---------------- TRAINS ----------------
@app.route("/trains", methods=["GET"])
def get_trains():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM Train")
    data = cur.fetchall()

    conn.close()
    return jsonify(data)


@app.route("/add_train", methods=["POST"])
def add_train():
    data = request.json

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO Train 
        (Train_ID, Train_Name, Source, Destination, Departure_Time, Arrival_Time)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        int(time.time()),
        data.get('name'),
        data.get('src'),
        data.get('dst'),
        data.get('dep'),
        data.get('arr')
    ))

    conn.commit()
    conn.close()

    return jsonify({"message": "Train added"})


# ---------------- TICKETS ----------------
@app.route("/tickets", methods=["GET"])
def get_tickets():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
            t.Ticket_ID,
            p.Name,
            tr.Train_Name,
            t.Journey_Date,
            t.Seat_No,
            'General',
            t.Status
        FROM Ticket t
        JOIN Passenger p ON t.Passenger_ID = p.Passenger_ID
        JOIN Train tr ON t.Train_ID = tr.Train_ID
        ORDER BY t.Ticket_ID DESC
    """)

    data = cur.fetchall()

    conn.close()
    return jsonify(data)


@app.route("/ticket/<int:ticket_id>", methods=["GET"])
def get_ticket(ticket_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
            t.Ticket_ID,
            p.Name,
            tr.Train_Name,
            t.Journey_Date,
            t.Seat_No,
            t.Status,
            tr.Source || ' → ' || tr.Destination
        FROM Ticket t
        JOIN Passenger p ON t.Passenger_ID = p.Passenger_ID
        JOIN Train tr ON t.Train_ID = tr.Train_ID
        WHERE t.Ticket_ID = ?
    """, (ticket_id,))

    data = cur.fetchone()

    conn.close()

    if data:
        return jsonify(data)
    else:
        return jsonify({"error": "Ticket not found"}), 404


@app.route("/book_ticket", methods=["POST"])
def book_ticket():
    data = request.json

    conn = get_connection()
    cur = conn.cursor()

    seat_number = int(re.search(r'\d+', str(data.get('seat'))).group())

    cur.execute("""
        INSERT INTO Ticket 
        (Ticket_ID, Journey_Date, Seat_No, Status, Passenger_ID, Train_ID)
        VALUES (?, ?, ?, 'Booked', ?, ?)
    """, (
        int(data.get('ticket_id')),
        data.get('date'),
        seat_number,
        int(data.get('passenger_id')),
        int(data.get('train_id'))
    ))

    conn.commit()
    conn.close()

    return jsonify({"message": "Ticket booked"})


@app.route("/cancel_ticket/<int:ticket_id>", methods=["PUT"])
def cancel_ticket(ticket_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE Ticket SET Status = 'Cancelled'
        WHERE Ticket_ID = ?
    """, (ticket_id,))

    conn.commit()
    conn.close()

    return jsonify({"message": "Ticket cancelled"})


# ---------------- PAYMENTS ----------------
@app.route("/payments", methods=["GET"])
def get_payments():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
            Ticket_ID,
            Ticket_ID,
            500,
            'UPI',
            Journey_Date,
            CASE 
                WHEN Status = 'Booked' THEN 'Paid' 
                ELSE 'Refunded' 
            END
        FROM Ticket
    """)

    data = cur.fetchall()

    conn.close()
    return jsonify(data)


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)