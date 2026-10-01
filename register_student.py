from database import add_student

student_id = input("Enter Student ID: ")
name = input("Enter Student Name: ")
department = input("Enter Department: ")
year = input("Enter Year: ")

add_student(student_id, name, department, year)

print("Student registered successfully!")