import sqlite3

DATABASE = "attendance.db"


def get_connection():
    connection = sqlite3.connect(
        DATABASE,
        timeout=10
    )

    connection.execute(
        "PRAGMA busy_timeout = 10000"
    )

    return connection


def create_database():
    connection = get_connection()

    try:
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

        # Check existing attendance columns
        cursor.execute(
            "PRAGMA table_info(attendance)"
        )

        columns = [
            row[1]
            for row in cursor.fetchall()
        ]

        # Add student_id if old database doesn't have it
        if "student_id" not in columns:
            cursor.execute("""
                ALTER TABLE attendance
                ADD COLUMN student_id INTEGER
            """)

        # Add register_no if missing
        if "register_no" not in columns:
            cursor.execute("""
                ALTER TABLE attendance
                ADD COLUMN register_no TEXT
            """)

        # Add name if missing
        if "name" not in columns:
            cursor.execute("""
                ALTER TABLE attendance
                ADD COLUMN name TEXT
            """)

        # Add date if missing
        if "date" not in columns:
            cursor.execute("""
                ALTER TABLE attendance
                ADD COLUMN date TEXT
            """)

        # Add time if missing
        if "time" not in columns:
            cursor.execute("""
                ALTER TABLE attendance
                ADD COLUMN time TEXT
            """)

        # Add status if missing
        if "status" not in columns:
            cursor.execute("""
                ALTER TABLE attendance
                ADD COLUMN status TEXT
            """)

        connection.commit()

    finally:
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
    connection = get_connection()

    try:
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

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_students():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                id,
                name,
                register_no,
                department,
                year,
                semester,
                email,
                phone
            FROM students
            ORDER BY id DESC
        """)

        return cursor.fetchall()

    finally:
        connection.close()