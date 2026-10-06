from flask import Flask, render_template, request, redirect

from database import (
    create_database,
    add_student,
    get_students
)

from report import get_attendance_report


app = Flask(__name__)


# =========================
# CREATE DATABASE
# =========================

create_database()


# =========================
# HOME / DASHBOARD
# =========================

@app.route("/")
def home():

    students = get_students()

    return render_template(
        "dashboard.html",
        students=students
    )


# =========================
# STUDENT REGISTRATION
# =========================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        register_no = request.form["register_no"]
        department = request.form["department"]
        year = request.form["year"]
        semester = request.form["semester"]
        email = request.form["email"]
        phone = request.form["phone"]

        add_student(
            name,
            register_no,
            department,
            year,
            semester,
            email,
            phone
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
# RECEIVE CAMERA PHOTO
# =========================

@app.route("/capture-attendance", methods=["POST"])
def capture_attendance():

    photo = request.files.get("photo")


    if photo is None:

        return {
            "message": "No photo received."
        }, 400


    # Save captured photo
    photo.save("attendance_photo.jpg")


    return {
        "message": "Photo captured successfully!"
    }


# =========================
# ATTENDANCE REPORT
# =========================

@app.route("/report")
def report():

    records = get_attendance_report()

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