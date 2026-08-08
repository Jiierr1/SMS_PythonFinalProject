from models.enrollment import Enrollment
from utils.json_helper import JsonHelper
from tabulate import tabulate


class EnrollmentService:

    FILE_NAME = "enrollments.json"

    def __init__(self):
        self.enrollments = JsonHelper.load_json(self.FILE_NAME)
        self.students = JsonHelper.load_json("students.json")
        self.courses = JsonHelper.load_json("courses.json")

    def save(self):
        JsonHelper.save_json(self.FILE_NAME, self.enrollments)

    # ==========================
    # Enroll Student
    # ==========================
    def enroll_student(self):

        student_id = input("Student ID: ")

        if not any(s["student_id"] == student_id for s in self.students):
            print("Student not found.")
            return

        course_id = input("Course ID: ")

        if not any(c["course_id"] == course_id for c in self.courses):
            print("Course not found.")
            return

        # Prevent duplicate enrollment
        for enrollment in self.enrollments:
            if enrollment["student_id"] == student_id and enrollment["course_id"] == course_id:
                print("Student is already enrolled in this course.")
                return

        enroll_date = input("Enrollment Date (YYYY-MM-DD): ")

        enrollment = Enrollment(
            student_id,
            course_id,
            enroll_date
        )

        self.enrollments.append(enrollment.to_dict())
        self.save()

        print("Student enrolled successfully.")

    # ==========================
    # Remove Enrollment
    # ==========================
    def remove_enrollment(self):

        student_id = input("Student ID: ")
        course_id = input("Course ID: ")

        for enrollment in self.enrollments:

            if enrollment["student_id"] == student_id and enrollment["course_id"] == course_id:

                self.enrollments.remove(enrollment)
                self.save()

                print("Enrollment removed successfully.")
                return

        print("Enrollment not found.")

    # ==========================
    # View Enrollments
    # ==========================
    def view_enrollments(self):

        if not self.enrollments:
            print("No enrollments found.")
            return

        table = []

        for enrollment in self.enrollments:
            table.append([
                enrollment["student_id"],
                enrollment["course_id"],
                enrollment["enroll_date"]
            ])

        print(tabulate(
            table,
            headers=["Student ID", "Course ID", "Enroll Date"],
            tablefmt="grid"
        ))
        


    def enrollment_management_menu():
        enrollment_service = EnrollmentService()
        while True:

            print("\n                        [Enrollment Management]                  ")
            print("--------------------------------------------------------------")
            print("|                [1.] Enroll Student                           |")
            print("|                [2.] View Enrollments                         |")
            print("|                [3.] Remove Enrollment                        |")
            print("|                [0.] Back                                     |")
            print("|------------------------------------------------------------- |")

            choice = input("Choose: ")

            if choice == "1":
                enrollment_service.enroll_student()

            elif choice == "2":
                enrollment_service.view_enrollments()

            elif choice == "3":
                enrollment_service.remove_enrollment()

            elif choice == "0":
                break

            else:
                print("Invalid choice.")