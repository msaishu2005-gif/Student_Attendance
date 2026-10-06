from database import add_student


def register_student():

    print("\n--- Student Registration ---")

    name = input("Student Name: ")
    register_no = input("Register Number: ")
    department = input("Department: ")
    year = input("Year: ")
    semester = input("Semester: ")
    email = input("Email: ")
    phone = input("Phone: ")

    add_student(
        name,
        register_no,
        department,
        year,
        semester,
        email,
        phone
    )

    print("\nStudent registered successfully!")