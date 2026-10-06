from flask import (
    Flask,
    render_template,
    request,
    redirect
)

from database import (
    create_database,
    add_student,
    get_students
)

from report import get_attendance_report

from face_recognition_opencv import (
    recognize_and_mark_attendance
)

import os
import base64
import re


app = Flask(__name__)


# Create database and tables
create_database()


# Face image folder
FACE_FOLDER = "faces"

os.makedirs(
    FACE_FOLDER,
    exist_ok=True
)


# =========================
# DASHBOARD
# =========================

@app.route("/")
def home():

    students = get_students()

    return render_template(
        "dashboard.html",
        students=students
    )


# =========================
# REGISTER STUDENT
# =========================

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        name = request.form["name"]

        register_no = request.form[
            "register_no"
        ]

        department = request.form[
            "department"
        ]

        year = request.form[
            "year"
        ]

        semester = request.form[
            "semester"
        ]

        email = request.form[
            "email"
        ]

        phone = request.form[
            "phone"
        ]


        # Save student details
        add_student(
            name,
            register_no,
            department,
            year,
            semester,
            email,
            phone
        )


        # Get captured face image
        face_data = request.form.get(
            "face_captured",
            ""
        )


        if face_data:

            try:

                # Remove base64 header
                image_data = re.sub(
                    "^data:image/.+;base64,",
                    "",
                    face_data
                )

                # Decode image
                image_bytes = base64.b64decode(
                    image_data
                )


                # Make register number safe
                safe_register_no = re.sub(
                    r"[^a-zA-Z0-9_-]",
                    "_",
                    register_no
                )


                # Save face image
                filename = (
                    safe_register_no +
                    ".jpg"
                )

                filepath = os.path.join(
                    FACE_FOLDER,
                    filename
                )


                with open(
                    filepath,
                    "wb"
                ) as file:

                    file.write(
                        image_bytes
                    )


                print(
                    "Face image saved:",
                    filepath
                )


            except Exception as error:

                print(
                    "Face image save error:",
                    error
                )


        return redirect("/")


    return render_template(
        "register.html"
    )


# =========================
# MARK ATTENDANCE PAGE
# =========================

@app.route("/attendance")
def attendance_page():

    return render_template(
        "camera.html"
    )


# =========================
# CAPTURE + RECOGNIZE FACE
# =========================

@app.route(
    "/capture-attendance",
    methods=["POST"]
)
def capture_attendance():

    photo = request.files.get(
        "photo"
    )


    # Check photo
    if photo is None:

        return {
            "success": False,
            "message":
                "No photo received."
        }, 400


    # Temporary attendance photo
    photo_path = (
        "attendance_photo.jpg"
    )


    try:

        # Save captured image
        photo.save(
            photo_path
        )


        # Recognize face
        result = (
            recognize_and_mark_attendance(
                photo_path
            )
        )


        return result


    except Exception as error:

        print(
            "Attendance error:",
            error
        )

        return {
            "success": False,
            "message":
                "An error occurred while "
                "processing attendance."
        }, 500


# =========================
# ATTENDANCE REPORT
# =========================

@app.route("/report")
def report():

    records = (
        get_attendance_report()
    )

    return render_template(
        "report.html",
        records=records
    )


# =========================
# RUN APPLICATION
# =========================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )