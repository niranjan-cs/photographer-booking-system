from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",
    database="photographer_db"
)

cursor = db.cursor()

@app.route('/book', methods=['POST'])
def book():

    data = request.json

    sql = "INSERT INTO bookings (name, photographer, date, location) VALUES (%s,%s,%s,%s)"

    values = (
        data['name'],
        data['photographer'],
        data['date'],
        data['location']
    )

    cursor.execute(sql, values)
    db.commit()

    return jsonify({"message":"Photographer Booked Successfully"})


@app.route('/bookings')
def get_bookings():

    cursor.execute("SELECT * FROM bookings")

    rows = cursor.fetchall()

    booking_list = []

    for row in rows:

        booking_list.append({
            "name":row[1],
            "photographer":row[2],
            "date":row[3],
            "location":row[4]
        })

    return jsonify(booking_list)


if __name__ == '__main__':
    app.run(debug=True)