import sqlite3

DB_NAME = "lifelink.db"

def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS donors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        blood_group TEXT,
        age INTEGER,
        phone TEXT,
        location TEXT,
        availability TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS hospitals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        hospital_name TEXT,
        contact TEXT,
        location TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS blood_requests (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        hospital_name TEXT,
        blood_group TEXT,
        units_needed INTEGER,
        emergency_level TEXT,
        location TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS donor_responses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        donor_name TEXT,
        request_id INTEGER,
        response TEXT
    )
    """)

    conn.commit()
    conn.close()

create_tables()