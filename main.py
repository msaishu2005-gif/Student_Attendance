from database import create_tables
import os
import sys
import subprocess

create_tables()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def run_program(filename):
    file_path = os.path.join(BASE_DIR, filename)

    if os.path.exists(file_path):
        subprocess.run([sys.executable, file_path])
    else:
        print("File not found:", file_path)


while True:

    print("\n==============================")
    print(" STUDENT ATTENDANCE SYSTEM")
    print("==============================")

    print("1. Register Student")
    print("2. Capture Face")
    print("3. Train Faces")
    print("4. Start Attendance")
    print("5. View Attendance Report")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        run_program("register_student.py")

    elif choice == "2":
        run_program("face_capture.py")

    elif choice == "3":
        run_program("train_faces.py")

    elif choice == "4":
        run_program("face_recognition_attendance.py")

    elif choice == "5":
        run_program("report.py")

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice")