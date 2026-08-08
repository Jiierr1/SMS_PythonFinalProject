# Student Management System

A simple **Student Management System** built with **Python**, **OOP**, and **JSON** for local data storage.

The system allows administrators to manage students, courses, enrollments, grades, attendance, and users.

---

## Features

### User Management

- Create Admin User
- Create Student User
- View Users
- Search User
- Update Password
- Delete Student User
- Delete Admin User

### Student Management

- Add Student
- View Students
- Search Student
- Update Student
- Delete Student

### Course Management

- Add Course
- View Courses
- Search Course
- Update Course
- Delete Course

### Enrollment Management

- Enroll Student
- Remove Enrollment
- View Enrollments

### Grade Management

- Add Grade
- Update Grade
- View Grades

### Attendance Management

- Mark Attendance
- View Attendance

---

## Technologies

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- Tabulate
- Git & GitHub

---

## Data Models

### User

```text
id
username
password
role
student_id
```

Users can have two roles:

```text
admin
student
```

### Student

```text
student_id
full_name
gender
phone
email
```

### Course

```text
course_id
course_name
credit
description
```

### Enrollment

```text
student_id
course_id
enroll_date
```

### Grade

```text
student_id
course_id
grade
```

### Attendance

```text
student_id
course_id
date
status
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Jiierr1/SMS_PythonFinalProject.git
```

### 3. Create a virtual environment

Windows:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

Run:

```bash
python main.py
```

The application will display the main menu.

```text
========================================
       STUDENT MANAGEMENT SYSTEM
========================================

1. Login
0. Exit

Choose:
```

---

## Admin Menu

After logging in as an administrator:

```text
========================================
              ADMIN MENU
========================================

1. User Management
2. Student Management
3. Course Management
4. Enrollment Management
5. Grade Management
6. Attendance Management
0. Logout
```

---

## JSON Data Storage

This project uses JSON files instead of a database.

Example:

### `courses.json`

```json
[
  {
    "course_id": "C001",
    "course_name": "Python Programming",
    "credit": 3,
    "description": "Learn Python programming and OOP."
  }
]
```

### `enrollments.json`

```json
[
  {
    "student_id": "S001",
    "course_id": "C001",
    "enroll_date": "2026-08-08"
  }
]
```

### `grades.json`

```json
[
  {
    "student_id": "S001",
    "course_id": "C001",
    "grade": "A"
  }
]
```

### `attendance.json`

```json
[
  {
    "student_id": "S001",
    "course_id": "C001",
    "date": "2026-08-08",
    "status": "Present"
  }
]
```

---

## Architecture

The project uses a simple layered structure:

```text
             main.py
                │
                ▼
             Menus
                │
                ▼
            Services
                │
                ▼
             Models
                │
                ▼
             JSON Data
```

### Models

Models represent the data in the system.

Example:

```text
Student
Course
Enrollment
Grade
Attendance
User
```

### Services

Services contain the application logic.

Example:

```text
StudentService
CourseService
EnrollmentService
GradeService
AttendanceService
UserService
```

### Menus

Menus handle user input and display options.

---

## Requirements

The project requires:

- Python 3.x
- pip
- Tabulate

Install the required package:

```bash
pip install -r requirements.txt
```

---

## Future Improvements

Possible improvements for future versions:

- Password hashing
- Better input validation
- Student login
- Student dashboard
- Admin authentication
- Search and filtering
- Database integration
- MySQL/PostgreSQL support
- REST API using Flask or FastAPI
- Web interface
- Role-based authorization

---

## Author

**Men Chhorvy**

Computer Science Student

---

## License

This project is created for **learning and educational purposes**.
