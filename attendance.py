import cv2
import face_recognition
import pickle
import sqlite3
from datetime import datetime


def mark_attendance():

    # Load trained faces
    with open(
        "encodings/encodings.pkl",
        "rb"
    ) as file:

        data = pickle.load(file)

    known_encodings = data["encodings"]
    known_registers = data["registers"]

    camera = cv2.VideoCapture(0)

    recognized = False

    while True:

        ret, frame = camera.read()

        if not ret:
            break

        small_frame = cv2.resize(
            frame,
            (0, 0),
            fx=0.25,
            fy=0.25
        )

        rgb_frame = cv2.cvtColor(
            small_frame,
            cv2.COLOR_BGR2RGB
        )

        locations = face_recognition.face_locations(
            rgb_frame
        )

        encodings = face_recognition.face_encodings(
            rgb_frame,
            locations
        )

        for face_encoding in encodings:

            matches = face_recognition.compare_faces(
                known_encodings,
                face_encoding
            )

            if True in matches:

                index = matches.index(True)

                register_no = known_registers[index]

                save_attendance(register_no)

                recognized = True

                break

        cv2.imshow(
            "Attendance",
            frame
        )

        if recognized:
            break

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()
    cv2.destroyAllWindows()


def save_attendance(register_no):

    connection = sqlite3.connect(
        "attendance.db"
    )

    cursor = connection.cursor()

    # Get student details
    cursor.execute("""
        SELECT name
        FROM students
        WHERE register_no = ?
    """, (register_no,))

    student = cursor.fetchone()

    if student is None:

        connection.close()

        print("Student not found")

        return

    name = student[0]

    now = datetime.now()

    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    # Check duplicate attendance
    cursor.execute("""
        SELECT * FROM attendance
        WHERE register_no = ?
        AND date = ?
    """, (register_no, date))

    already_marked = cursor.fetchone()

    if already_marked:

        print("Attendance already marked!")

    else:

        cursor.execute("""
            INSERT INTO attendance
            (register_no, name, date, time, status)
            VALUES (?, ?, ?, ?, ?)
        """, (
            register_no,
            name,
            date,
            time,
            "Present"
        ))

        connection.commit()

        print("Attendance marked successfully!")

    connection.close()