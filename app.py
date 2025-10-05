from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # required for flash messages

# ---------------- Database connection ----------------
def get_db_connection():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='19841225#Sha',  # replace with your MySQL password
        database='hotel5'
    )
    return conn

# ---------------- Home Page ----------------
@app.route('/')
def home():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Fetch available 4-star rooms
    cursor.execute("""
        SELECT * FROM room5 
        WHERE star=4 AND id NOT IN (SELECT room_id FROM bookings5)
    """)
    four_star_rooms = cursor.fetchall()

    # Fetch available 5-star rooms
    cursor.execute("""
        SELECT * FROM room5 
        WHERE star=5 AND id NOT IN (SELECT room_id FROM bookings5)
    """)
    five_star_rooms = cursor.fetchall()

    conn.close()
    return render_template('home.html', four_star_rooms=four_star_rooms, five_star_rooms=five_star_rooms)

# ---------------- Available Rooms ----------------
@app.route('/available_rooms')
def available_rooms():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT * FROM room5 
        WHERE id NOT IN (SELECT room_id FROM bookings5)
    """)
    rooms = cursor.fetchall()
    conn.close()
    return render_template('available_rooms.html', rooms=rooms)

# ---------------- Booked Rooms ----------------
@app.route('/booked_rooms')
def booked_rooms():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT b.id as booking_id, r.room_number, r.star, b.customer_name, b.phone, b.checkin, b.checkout, b.total_price
        FROM bookings5 b
        JOIN room5 r ON b.room_id = r.id
    """)
    bookings = cursor.fetchall()
    conn.close()
    return render_template('booked_rooms.html', bookings=bookings)

# ---------------- Cancel Booking ----------------
@app.route('/cancel/<int:booking_id>')
def cancel_booking(booking_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM bookings5 WHERE id = %s", (booking_id,))
    conn.commit()
    conn.close()
    flash("Booking cancelled successfully.", "success")
    return redirect(url_for('booked_rooms'))

# ---------------- Book Room ----------------
@app.route('/book/<int:room_id>', methods=['GET', 'POST'])
def book_room(room_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Get room details
    cursor.execute("SELECT * FROM room5 WHERE id=%s", (room_id,))
    room = cursor.fetchone()

    if request.method == 'POST':
        customer_name = request.form['customer_name']
        phone = request.form['phone']
        checkin = request.form['checkin']
        checkout = request.form['checkout']

        # Calculate total days and total price
        checkin_date = datetime.strptime(checkin, '%Y-%m-%d')
        checkout_date = datetime.strptime(checkout, '%Y-%m-%d')
        days = (checkout_date - checkin_date).days
        if days < 1:
            days = 1
        total_price = days * float(room['price'])

        # Insert booking
        cursor.execute("""
            INSERT INTO bookings5 (room_id, customer_name, phone, checkin, checkout, total_price)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (room_id, customer_name, phone, checkin, checkout, total_price))
        conn.commit()
        conn.close()

        flash(f"Booking Successful for Room {room['room_number']}!", "success")
        return redirect(url_for('booked_rooms'))

    conn.close()
    return render_template('book_room.html', room=room)

# ---------------- Run App ----------------
if __name__ == '__main__':
    app.run(debug=True)
