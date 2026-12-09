# 🎓 Student Attendance Management System

A Python-based Student Attendance Management System that uses Face Recognition to identify students and automatically record their attendance.

## 📌 Project Overview

The Student Attendance Management System is designed to simplify and automate the process of recording student attendance.

The system allows users to register students, capture facial images, train a face recognition model, recognize students through a camera, and maintain attendance records.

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
- Flask
- OpenCV
- Face Recognition
- SQLite
- CSV
- NumPy
- HTML
- CSS

## ⚙️ How It Works

### 1. Register Student
Enter the student's details and assign a unique Student ID.

### 2. Capture Face
Capture face images of the registered student using a camera.

### 3. Train Faces
Train the face recognition model using the captured images.

### 4. Start Attendance
The system recognizes registered students and automatically marks their attendance as Present.

### 5. View Attendance Report
View attendance records and export them as a CSV file.

## 🚀 How to Run Locally

### Prerequisites

- Python 3.9 or later
- Visual Studio Code
- Webcam
- Required Python libraries

### Step 1: Clone the Repository

```bash
git clone https://github.com/msaishu2005-gif/Student_Attendance.git
```

### Step 2: Open the Project Folder

```bash
cd Student_Attendance
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

For the Flask web application:

```bash
python app.py
```

If the application uses the command-line interface, run:

```bash
python main.py
```

Open the local URL displayed in the terminal to access the application.

## ☁️ Render Deployment

The Flask web application can be deployed using Render.

### Step 1: Create a Render Account

Visit [Render](https://render.com/) and sign in.

### Step 2: Create a Web Service

- Select **New +**.
- Choose **Web Service**.
- Connect your GitHub account.
- Select the `Student_Attendance` repository.

### Step 3: Configure the Deployment

Use the following settings:

| Setting | Value |
|---|---|
| Environment | Python |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |
| Branch | `master` |

### Step 4: Deploy

Click **Deploy Web Service** and wait for the build and deployment process to complete.

### Important Deployment Note

- Render does not provide direct access to your personal computer's webcam.
- Camera-based face recognition using the server's `cv2.VideoCapture(0)` may not work on Render.
- SQLite data stored on Render's temporary filesystem may not persist after certain restarts or redeployments. Persistent storage must be configured if attendance records need to be retained.
- Face images, trained encodings, and personal student records are not included in this public repository.

## 📂 Project Structure

```text
Student_Attendance/
│
├── app.py
├── main.py
├── attendance.py
├── database.py
├── face_capture.py
├── face_recognition_attendance.py
├── face_recognition_opencv.py
├── register_student.py
├── report.py
├── train_faces.py
├── requirements.txt
├── README.md
│
├── static/
│   └── style.css
│
└── templates/
    ├── camera.html
    ├── dashboard.html
    ├── login.html
    ├── register.html
    └── report.html
```

## 🔒 Data Privacy

This repository contains the project source code only.

Personal student information, face images, attendance databases, and trained face encodings are excluded to protect student privacy.

## 👩‍💻 Author

**Student Attendance Management System**

