import cv2
import face_recognition
import pickle
import sqlite3
from datetime import datetime

with open("encodings/data.pkl", "rb") as file:
    data = pickle.load(file)

known_encodings = data["encodings"]
known_names = data["names"]

conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

camera = cv2.VideoCapture(0)

marked = set()

while True:

    ret, frame = camera.read()

    if not ret:
        break

    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)

    rgb_frame = cv2.cvtColor(
        small_frame,
        cv2.COLOR_BGR2RGB
    )

    face_locations = face_recognition.face_locations(rgb_frame)

    face_encodings = face_recognition.face_encodings(
        rgb_frame,
        face_locations
    )

    for face_encoding, location in zip(
        face_encodings,
        face_locations
    ):

        matches = face_recognition.compare_faces(
    known_encodings,
    face_encoding,
    tolerance=0.5
)

        name = "Unknown"
        student_id = ""

        if True in matches:

            first_match = matches.index(True)

            student_id = known_names[first_match]

            cursor.execute("""
            SELECT name FROM students
            WHERE student_id = ?
            """, (student_id,))

            result = cursor.fetchone()

            if result:
                name = result[0]

                today = datetime.now().strftime("%Y-%m-%d")
                current_time = datetime.now().strftime("%H:%M:%S")

                if student_id not in marked:

                    cursor.execute("""
                    SELECT * FROM attendance
                    WHERE student_id = ? AND date = ?
                    """, (student_id, today))

                    existing = cursor.fetchone()

                    if existing is None:

                        cursor.execute("""
                        INSERT INTO attendance
                        (student_id, name, date, time, status)
                        VALUES (?, ?, ?, ?, ?)
                        """,
                        (
                            student_id,
                            name,
                            today,
                            current_time,
                            "Present"
                        ))

                        conn.commit()

                        marked.add(student_id)

                        print(
                            name,
                            "Attendance Marked"
                        )

        top, right, bottom, left = location

        top *= 4
        right *= 4
        bottom *= 4
        left *= 4

        cv2.rectangle(
            frame,
            (left, top),
            (right, bottom),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            name,
            (left, top - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.imshow(
        "Student Attendance",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
conn.close()
cv2.destroyAllWindows()