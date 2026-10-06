import cv2
import os
import sqlite3
from datetime import datetime


DATABASE = "attendance.db"
FACE_FOLDER = "faces"

# Haar Cascade for face detection
FACE_CASCADE = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)


def get_face(image):
    """
    Detect the largest face in an image.
    Returns cropped grayscale face or None.
    """

    if image is None:
        return None

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    faces = FACE_CASCADE.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(80, 80)
    )

    if len(faces) == 0:
        return None

    # Select largest face
    x, y, w, h = max(
        faces,
        key=lambda rectangle: rectangle[2] * rectangle[3]
    )

    face = gray[y:y + h, x:x + w]

    # Fixed size for LBPH
    face = cv2.resize(face, (200, 200))

    # Improve contrast
    face = cv2.equalizeHist(face)

    return face


def create_recognizer():
    """
    Create OpenCV LBPH face recognizer.
    """

    if not hasattr(cv2, "face"):
        raise RuntimeError(
            "OpenCV face module is not available. "
            "Make sure opencv-contrib-python-headless is installed."
        )

    recognizer = cv2.face.LBPHFaceRecognizer_create(
        radius=1,
        neighbors=8,
        grid_x=8,
        grid_y=8
    )

    return recognizer


def train_recognizer():
    """
    Train LBPH using images stored in faces/ folder.

    File name format:
        register_number.jpg

    Example:
        101.jpg
        102.jpg
        103.jpg
    """

    if not os.path.exists(FACE_FOLDER):
        raise RuntimeError("faces folder not found.")

    images = []
    labels = []
    label_to_register = {}

    label = 0

    for filename in sorted(os.listdir(FACE_FOLDER)):

        if not filename.lower().endswith(
            (".jpg", ".jpeg", ".png")
        ):
            continue

        filepath = os.path.join(
            FACE_FOLDER,
            filename
        )

        image = cv2.imread(filepath)

        if image is None:
            continue

        face = get_face(image)

        if face is None:
            print(
                "No face detected in:",
                filename
            )
            continue

        register_no = os.path.splitext(
            filename
        )[0]

        images.append(face)
        labels.append(label)

        label_to_register[label] = register_no

        # Add flipped face as another training sample
        flipped_face = cv2.flip(face, 1)

        images.append(flipped_face)
        labels.append(label)

        label += 1

    if len(images) == 0:
        raise RuntimeError(
            "No usable face images found. "
            "Please register a student with a clear face photo."
        )

    recognizer = create_recognizer()

    recognizer.train(
        images,
        __import__("numpy").array(labels)
    )

    return recognizer, label_to_register


def mark_attendance(register_no):
    """
    Mark attendance for recognized student.
    Avoid duplicate attendance on the same day.
    """

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    # Get student details
    cursor.execute(
        """
        SELECT id, name
        FROM students
        WHERE register_no = ?
        """,
        (register_no,)
    )

    student = cursor.fetchone()

    if student is None:
        connection.close()

        return {
            "success": False,
            "message": "Student not found."
        }

    student_id = student[0]
    name = student[1]

    now = datetime.now()

    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    # Check whether attendance already exists today
    cursor.execute(
        """
        SELECT id
        FROM attendance
        WHERE register_no = ?
        AND date = ?
        """,
        (
            register_no,
            date
        )
    )

    existing = cursor.fetchone()

    if existing is not None:

        connection.close()

        return {
            "success": True,
            "already_marked": True,
            "register_no": register_no,
            "name": name,
            "message":
                f"Attendance already marked for {name} today."
        }

    # Insert attendance
    cursor.execute(
        """
        INSERT INTO attendance
        (
            student_id,
            register_no,
            name,
            date,
            time,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            student_id,
            register_no,
            name,
            date,
            time,
            "Present"
        )
    )

    connection.commit()
    connection.close()

    return {
        "success": True,
        "already_marked": False,
        "register_no": register_no,
        "name": name,
        "date": date,
        "time": time,
        "message":
            f"Attendance marked successfully for {name}."
    }


def recognize_and_mark_attendance(photo_path):
    """
    Recognize face from captured attendance photo
    and mark attendance.
    """

    if not os.path.exists(photo_path):
        return {
            "success": False,
            "message": "Attendance photo not found."
        }

    # Train recognizer from registered faces
    try:
        recognizer, label_to_register = train_recognizer()

    except Exception as error:

        return {
            "success": False,
            "message": str(error)
        }

    # Read attendance image
    image = cv2.imread(photo_path)

    if image is None:
        return {
            "success": False,
            "message": "Could not read attendance photo."
        }

    # Detect face
    face = get_face(image)

    if face is None:
        return {
            "success": False,
            "message":
                "No face detected. Please look clearly at the camera."
        }

    # Predict
    predicted_label, confidence = recognizer.predict(face)

    print(
        "Predicted label:",
        predicted_label
    )

    print(
        "LBPH distance:",
        confidence
    )

    # Lower distance = better match
    # Start with 85 as threshold
    if confidence > 85:
        return {
            "success": False,
            "message":
                "Face not recognized. Please try again."
        }

    register_no = label_to_register.get(
        predicted_label
    )

    if register_no is None:
        return {
            "success": False,
            "message":
                "Student could not be identified."
        }

    # Mark attendance
    result = mark_attendance(
        register_no
    )

    result["confidence"] = round(
        float(confidence),
        2
    )

    return result