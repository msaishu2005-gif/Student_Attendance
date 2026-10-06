import sqlite3

DATABASE = "attendance.db"


def get_attendance_report():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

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

    cursor.execute("""
        SELECT
            student_id,
            name,
            date,
            time,
            status
        FROM attendance
        ORDER BY date DESC, time DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records