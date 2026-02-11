import sqlite3

conn = sqlite3.connect("barber.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    phone TEXT,
    time TEXT
)
""")

conn.commit()

def add_booking(user_id, phone, time):
    cursor.execute(
        "INSERT INTO bookings (user_id, phone, time) VALUES (?, ?, ?)",
        (user_id, phone, time)
    )
    conn.commit()

def remove_booking(user_id):
    cursor.execute("DELETE FROM bookings WHERE user_id = ?", (user_id,))
    conn.commit()

def get_user_booking(user_id):
    cursor.execute("SELECT time FROM bookings WHERE user_id = ?", (user_id,))
    return cursor.fetchone()

def get_all_bookings():
    cursor.execute("SELECT time FROM bookings")
    return [row[0] for row in cursor.fetchall()]
