# 🎓 Student Attendance Management System

A Python-based Student Attendance Management System that uses Face Recognition to identify students and automatically record their attendance.

## 📌 Project Overview

The Student Attendance Management System is designed to simplify and automate the process of recording student attendance.

The system allows users to register students, capture their facial images, train a face recognition model, recognize students through a camera, and maintain attendance records.

## ✨ Features

- Student Registration
- Face Image Capture
- Face Recognition Model Training
- Automatic Student Recognition
- Automatic Attendance Marking
- Attendance Report Generation
- CSV Attendance Export
- SQLite Database

## 🛠️ Technologies Used

- Python
- OpenCV
- Face Recognition
- SQLite
- CSV
- NumPy

## ⚙️ How It Works

### 1. Register Student
Enter the student's details and assign a unique Student ID.

### 2. Capture Face
Capture face images of the registered student using the camera.

### 3. Train Faces
Train the face recognition model using the captured images.

### 4. Start Attendance
The system uses the camera to recognize registered students and automatically mark them as Present.

### 5. View Attendance Report
Attendance records can be viewed and exported as a CSV file.

## 🚀 How to Run

### Install Required Libraries

```bash
pip install opencv-python face-recognition numpy