import sqlite3
from datetime import datetime

def mark_attendance(student_id, name):

    conn = sqlite3.connect("attendance.db")

    cursor = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.now().strftime("%H:%M:%S")

    cursor.execute("""
    SELECT * FROM attendance
    WHERE student_id = ? AND date = ?
    """, (student_id, today))

    result = cursor.fetchone()

    if result is None:

        cursor.execute("""
        INSERT INTO attendance
        (student_id, name, date, time, status)
        VALUES (?, ?, ?, ?, ?)
        """,
        (student_id, name, today, current_time, "Present"))

        conn.commit()

        print(name, "Attendance Marked")

    else:

        print(name, "Attendance already marked")

    conn.close()