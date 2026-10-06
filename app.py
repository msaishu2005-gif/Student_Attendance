from flask import Flask, render_template, request, redirect

from database import (
    create_database,
    add_student,
    get_students
)

from report import get_attendance_report


app = Flask(__name__)


# Create database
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

        # Face capture is temporarily disabled
        # because Render server cannot access your computer webcam.

        return redirect("/")

    return render_template("register.html")


# =========================
# ATTENDANCE
# =========================

@app.route("/attendance")
def attendance_page():

    # Face recognition is temporarily disabled
    # on Render.

    return redirect("/report")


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