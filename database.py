import sqlite3

DATABASE = "attendance.db"


def create_database():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    # Students table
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

    # Attendance table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            register_no TEXT,
            name TEXT,
            date TEXT,
            time TEXT,
            status TEXT
        )
    """)

    connection.commit()
    connection.close()


def add_student(
    name,
    register_no,
    department,
    year,
    semester,
    email,
    phone
):

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO students
        (
            name,
            register_no,
            department,
            year,
            semester,
            email,
            phone
        )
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
    connection.close()


def get_students():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM students
    """)

    students = cursor.fetchall()

    connection.close()

    return students