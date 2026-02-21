import sqlite3
import logging

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            service TEXT NOT NULL,
            booking_date TEXT NOT NULL,
            booking_time TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
    logging.info("Database initialized.")

def add_booking(name: str, phone: str, service: str, booking_date: str, booking_time: str):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO bookings (name, phone, service, booking_date, booking_time)
        VALUES (?, ?, ?, ?, ?)
    ''', (name, phone, service, booking_date, booking_time))
    conn.commit()
    conn.close()

def get_all_bookings():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id, name, phone, service, booking_date, booking_time FROM bookings')
    bookings = cursor.fetchall()
    conn.close()
    return bookings

def delete_booking(booking_id: int):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM bookings WHERE id = ?', (booking_id,))
    conn.commit()
    conn.close()
