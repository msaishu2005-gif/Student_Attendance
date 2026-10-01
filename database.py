import sqlite3

def connect_database():
    return sqlite3.connect("attendance.db")


def create_tables():
    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        student_id TEXT PRIMARY KEY,
        name TEXT,
        department TEXT,
        year TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT,
        name TEXT,
        date TEXT,
        time TEXT,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_student(student_id, name, department, year):
    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO students
    VALUES (?, ?, ?, ?)
    """, (student_id, name, department, year))

    conn.commit()
    conn.close()