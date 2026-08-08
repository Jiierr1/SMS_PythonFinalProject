from models.grade import Grade
from utils.json_helper import JsonHelper
from tabulate import tabulate


class GradeService:

    FILE_NAME = "grades.json"

    def __init__(self):
        self.grades = JsonHelper.load_json(self.FILE_NAME)
        self.students = JsonHelper.load_json("students.json")
        self.courses = JsonHelper.load_json("courses.json")

    def save(self):
        JsonHelper.save_json(self.FILE_NAME, self.grades)

    # ==========================
    # Add Grade
    # ==========================
    def add_grade(self):

        student_id = input("Student ID: ")

        if not any(s["student_id"] == student_id for s in self.students):
            print("Student not found.")
            return

        course_id = input("Course ID: ")

        if not any(c["course_id"] == course_id for c in self.courses):
            print("Course not found.")
            return

        for g in self.grades:
            if g["student_id"] == student_id and g["course_id"] == course_id:
                print("Grade already exists.")
                return

        grade = input("Grade: ")

        grade_data = Grade(
            student_id,
            course_id,
            grade
        )

        self.grades.append(grade_data.to_dict())
        self.save()

        print("Grade added successfully.")

    # ==========================
    # Update Grade
    # ==========================
    def update_grade(self):

        student_id = input("Student ID: ")
        course_id = input("Course ID: ")

        for g in self.grades:

            if g["student_id"] == student_id and g["course_id"] == course_id:

                g["grade"] = input("New Grade: ")

                self.save()

                print("Grade updated successfully.")
                return

        print("Grade not found.")

    # ==========================
    # View Grades
    # ==========================
    def view_grades(self):

        if not self.grades:
            print("No grades found.")
            return

        table = []

        for g in self.grades:
            table.append([
                g["student_id"],
                g["course_id"],
                g["grade"]
            ])

        print(tabulate(
            table,
            headers=["Student ID", "Course ID", "Grade"],
            tablefmt="grid"
        ))

    def grade_management_menu():
        grade_service = GradeService()
        while True:

            print("\n                        [Grade Management]                  ")
            print("--------------------------------------------------------------")
            print("|                [1.] Add Grade                               |")
            print("|                [2.] Update Grade                            |")
            print("|                [3.] View Grades                             |")
            print("|                [0.] Back                                    |")
            print("|-------------------------------------------------------------|")

            choice = input("Choose: ")

            if choice == "1":
                grade_service.add_grade()

            elif choice == "2":
                grade_service.update_grade()

            elif choice == "3":
                grade_service.view_grades()

            elif choice == "0":
                break

            else:
                print("Invalid choice.")