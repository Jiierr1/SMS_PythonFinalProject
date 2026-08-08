from models.student import Student
from utils.json_helper import JsonHelper
from service.user_service import UserService
from tabulate import tabulate


class StudentService:

    FILE_NAME = "students.json"


    def __init__(self):

        self.students = JsonHelper.load_json(
            self.FILE_NAME
        )

        self.user_service = UserService()



    def save(self):

        JsonHelper.save_json(
            self.FILE_NAME,
            self.students
        )



    # CREATE

    def add_student(self):

        student_id = input("Student ID: ")


        for student in self.students:

            if student["student_id"] == student_id:

                print("Student ID already exists")
                return



        name = input("Name: ")
        gender = input("Gender: ")
        email = input("Email: ")
        phone = input("Phone: ")


        student = Student(
            student_id,
            name,
            gender,
            email,
            phone
        )


        self.students.append(
            student.to_dict()
        )


        # Create login account

        username = input("Username: ")
        password = input("Password: ")


        result = self.user_service.create_student_user(
            username,
            password,
            student_id
        )


        if result:

            self.save()

            print(
                "Student created successfully"
            )

        else:

            print(
                "Account creation failed"
            )



    # READ

    def view_students(self):

        if not self.students:

            print("No students found")
            return



        table = []


        for student in self.students:

            table.append([
                student["student_id"],
                student["name"],
                student["gender"],
                student["email"],
                student["phone"]
            ])


        print(
            tabulate(
                table,
                headers=[
                    "ID",
                    "Name",
                    "Gender",
                    "Email",
                    "Phone"
                ],
                tablefmt="grid"
            )
        )



    # SEARCH

    def search_student(self):

        keyword = input("Enter Student ID or Name: ").strip().lower()

        results = []

        for student in self.students:

            student_id = student["student_id"].lower()
            name = student["name"].lower()

            if keyword in student_id or keyword in name:

                results.append([
                    student["student_id"],
                    student["name"],
                    student["gender"],
                    student["email"],
                    student["phone"]
                ])

        if not results:

            print("\n❌ No student found.")
            return

        print("\n==============================")
        print("        SEARCH RESULTS")
        print("================================")

        print(
            tabulate(
                results,
                headers=[
                    "Student ID",
                    "Name",
                    "Gender",
                    "Email",
                    "Phone"
                ],
                tablefmt="grid"
            )
        )



    # UPDATE

    def update_student(self):

        student_id = input(
            "Student ID: "
        )


        for student in self.students:


            if student["student_id"] == student_id:


                name = input(
                    "New name: "
                )

                email = input(
                    "New email: "
                )

                phone = input(
                    "New phone: "
                )


                if name:
                    student["name"] = name


                if email:
                    student["email"] = email


                if phone:
                    student["phone"] = phone



                self.save()


                print(
                    "Student updated"
                )

                return



        print(
            "Student not found"
        )



    # DELETE

    def delete_student(self):

        student_id = input(
            "Student ID: "
        )


        for student in self.students:


            if student["student_id"] == student_id:


                self.students.remove(student)


                # delete login account also

                self.user_service.delete_user_by_student(
                    student_id
                )


                self.save()


                print(
                    "Student deleted"
                )

                return



        print(
            "Student not found"
        )

    def student_management_menu():

        service = StudentService()

        while True:

            print("\n--------------------------------------------------------------")
            print("                         STUDENT MANAGEMENT")
            print("--------------------------------------------------------------")

            print("|                     [1.] Add Student                  |")
            print("|                     [2.] View Students                |")
            print("|                     [3.] Search Student               |")
            print("|                     [4.] Update Student               |")
            print("|                     [5.] Delete Student               |")
            print("|                     [6.] Back                         |")


            choice = input("Choose: ")


            if choice == "1":

                service.add_student()


            elif choice == "2":

                service.view_students()


            elif choice == "3":

                service.search_student()


            elif choice == "4":

                service.update_student()


            elif choice == "5":

                service.delete_student()


            elif choice == "6":

                break


            else:

                print("Invalid choice.")