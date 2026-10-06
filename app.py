from flask import Flask, render_template, request, redirect

from database import create_database
from database import add_student
from database import get_students

from face_capture import capture_faces
from train_faces import train_faces
from attendance import mark_attendance
from report import get_attendance_report

app = Flask(__name__)

create_database()


@app.route("/")
def home():
    students = get_students()

    return render_template(
        "dashboard.html",
        students=students
    )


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

        capture_faces(register_no)
        train_faces()

        return redirect("/")

    return render_template("register.html")


@app.route("/attendance")
def attendance_page():

    mark_attendance()

    return redirect("/report")


@app.route("/report")
def report():

    records = get_attendance_report()

    return render_template(
        "report.html",
        records=records
    )


if __name__ == "__main__":
    app.run(debug=True)