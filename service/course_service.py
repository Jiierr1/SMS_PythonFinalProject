from models.course import Course
from utils.json_helper import JsonHelper
from tabulate import tabulate


class CourseService:

    FILE_NAME = "courses.json"

    def __init__(self):
        self.courses = JsonHelper.load_json(self.FILE_NAME)

    def save(self):
        JsonHelper.save_json(self.FILE_NAME, self.courses)

    # ==========================
    # Create Course
    # ==========================
    def create_course(self):

        course_id = input("Course ID: ")

        for course in self.courses:
            if course["course_id"] == course_id:
                print("Course ID already exists.")
                return

        course_name = input("Course Name: ")
        credit = int(input("Credit: "))
        description = input("Description: ")

        course = Course(
            course_id,
            course_name,
            credit,
            description
        )

        self.courses.append(course.to_dict())
        self.save()

        print("Course created successfully.")

    # ==========================
    # View Courses
    # ==========================
    def view_courses(self):

        if not self.courses:
            print("No courses found.")
            return

        table = []

        for c in self.courses:
            table.append([
                c["course_id"],
                c["course_name"],
                c["credit"],
                c["description"]
            ])

        print(tabulate(
            table,
            headers=["ID", "Course Name", "Credit", "Description"],
            tablefmt="grid"
        ))

    # ==========================
    # Search Course
    # ==========================
    def search_course(self):

        course_id = input("Enter Course ID: ")

        for c in self.courses:
            if c["course_id"] == course_id:

                print("\nCourse Found")
                print("---------------------")
                print("ID :", c["course_id"])
                print("Name :", c["course_name"])
                print("Credit :", c["credit"])
                print("Description :", c["description"])
                return

        print("Course not found.")

    # ==========================
    # Update Course
    # ==========================
    def update_course(self):

        course_id = input("Enter Course ID: ")

        for c in self.courses:

            if c["course_id"] == course_id:

                c["course_name"] = input("New Course Name: ")
                c["credit"] = int(input("New Credit: "))
                c["description"] = input("New Description: ")

                self.save()

                print("Course updated successfully.")
                return

        print("Course not found.")

    # ==========================
    # Delete Course
    # ==========================
    def delete_course(self):

        course_id = input("Enter Course ID: ")

        for c in self.courses:

            if c["course_id"] == course_id:
                self.courses.remove(c)
                self.save()

                print("Course deleted successfully.")
                return

        print("Course not found.")


    def course_management_menu():
        course_service = CourseService()
        while True:

            print("\n                        [Course Management]                  ")
            print("--------------------------------------------------------------")
            print("|                [1.] Add Course                               |")
            print("|                [2.] View Courses                             |")
            print("|                [3.] Search Course                            |")
            print("|                [4.] Update Course                            |")
            print("|                [5.] Delete Course                            |")
            print("|                [0.] Back                                     |")
            print("|------------------------------------------------------------- |")
            print("0. Back")

            choice = input("Choose: ")

            if choice == "1":
                course_service.create_course()

            elif choice == "2":
                course_service.view_courses()

            elif choice == "3":
                course_service.search_course()

            elif choice == "4":
                course_service.update_course()

            elif choice == "5":
                course_service.delete_course()

            elif choice == "0":
                break

            else:
                print("Invalid choice.")