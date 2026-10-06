import sqlite3

DATABASE = "attendance.db"


def create_database():
    connection = sqlite3.connect(DATABASE, timeout=10)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            register_no TEXT UNIQUE NOT NULL,
            department TEXT,
            year TEXT,
            semester TEXT,
            email TEXT,
            phone TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            register_no TEXT,
            name TEXT,
            date TEXT,
            time TEXT,
            status TEXT
        )
    """)

    connection.commit()
    connection.close()


def add_student(name, register_no, department,
                year, semester, email, phone):

    connection = sqlite3.connect(DATABASE, timeout=10)
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO students
            (name, register_no, department, year,
             semester, email, phone)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            name,
            register_no,
            department,
            year,
            semester,
            email,
            phone
        ))

        connection.commit()

    finally:
        connection.close()


def get_students():

    connection = sqlite3.connect(DATABASE, timeout=10)
    cursor = connection.cursor()

    try:
        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()
        return students

    finally:
        connection.close()