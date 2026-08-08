from models.attendance import Attendance
from utils.json_helper import JsonHelper
from tabulate import tabulate


class AttendanceService:

    FILE_NAME = "attendance.json"

    def __init__(self):
        self.attendances = JsonHelper.load_json(self.FILE_NAME)
        self.students = JsonHelper.load_json("students.json")
        self.courses = JsonHelper.load_json("courses.json")

    def save(self):
        JsonHelper.save_json(self.FILE_NAME, self.attendances)

    # ==========================
    # Mark Attendance
    # ==========================
    def mark_attendance(self):

        student_id = input("Student ID: ")

        if not any(s["student_id"] == student_id for s in self.students):
            print("Student not found.")
            return

        course_id = input("Course ID: ")

        if not any(c["course_id"] == course_id for c in self.courses):
            print("Course not found.")
            return

        date = input("Date (YYYY-MM-DD): ")

        # Prevent duplicate attendance
        for attendance in self.attendances:
            if (
                attendance["student_id"] == student_id
                and attendance["course_id"] == course_id
                and attendance["date"] == date
            ):
                print("Attendance already marked.")
                return

        print("\nAttendance Status")
        print("1. Present")
        print("2. Absent")
        print("3. Late")

        choice = input("Choose: ")

        if choice == "1":
            status = "Present"
        elif choice == "2":
            status = "Absent"
        elif choice == "3":
            status = "Late"
        else:
            print("Invalid status.")
            return

        attendance = Attendance(
            student_id,
            course_id,
            date,
            status
        )

        self.attendances.append(attendance.to_dict())
        self.save()

        print("Attendance marked successfully.")

    # ==========================
    # View Attendance
    # ==========================
    def view_attendance(self):

        if not self.attendances:
            print("No attendance records found.")
            return

        table = []

        for attendance in self.attendances:
            table.append([
                attendance["student_id"],
                attendance["course_id"],
                attendance["date"],
                attendance["status"]
            ])

        print(tabulate(
            table,
            headers=[
                "Student ID",
                "Course ID",
                "Date",
                "Status"
            ],
            tablefmt="grid"
        ))

    
    def attendance_management_menu():
        attendance_service = AttendanceService()
        while True:

            print("\n                        [Attendance Management]                  ")
            print("--------------------------------------------------------------")
            print("|                [1.] Mark Attendance                           |")
            print("|                [2.] View Attendance                           |")
            print("|                [0.] Back                                      |")
            print("|-------------------------------------------------------------  |")

            choice = input("Choose: ")

            if choice == "1":
                attendance_service.mark_attendance()

            elif choice == "2":
                attendance_service.view_attendance()

            elif choice == "0":
                break

            else:
                print("Invalid choice.")