from utils.json_helper import JsonHelper
from tabulate import tabulate


# ==========================================
# STUDENT MENU
# ==========================================

def student_menu(current_user):

    while True:

        print("\n")
        print("=" * 60)
        print("           STUDENT MANAGEMENT SYSTEM")
        print("=" * 60)

        print(f"  Welcome, {current_user.get('username')}!")
        print()

        print("  [1]  View Profile")
        print("  [2]  View Courses")
        print("  [3]  View Grades")
        print("  [4]  View Attendance")
        print("  [5]  Logout")
        print("  [6]  Exit")

        print("=" * 60)

        choice = input("  Choose an option: ").strip()


        # View Profile
        if choice == "1":

            view_my_profile(current_user)


        # View Courses
        elif choice == "2":

            view_my_courses(current_user)


        # View Grades
        elif choice == "3":

            view_my_grades(current_user)


        # View Attendance
        elif choice == "4":

            view_my_attendance(current_user)


        # Logout
        elif choice == "5":

            print("\n  Logging out...")
            print("  ✅ Logout successful.\n")

            break


        # Exit
        elif choice == "6":

            print("\n  Thank you for using the system!")
            print("  Goodbye! 👋\n")

            exit()


        else:

            print("\n  ❌ Invalid choice. Please choose 1-6.")


# ==========================================
# VIEW PROFILE
# ==========================================

def view_my_profile(current_user):

    student_id = current_user.get("student_id")

    students = JsonHelper.load_json(
        "students.json"
    )


    for student in students:

        if student["student_id"] == student_id:

            print("\n")
            print("=" * 60)
            print("                     MY PROFILE")
            print("=" * 60)

            print(f"  Student ID : {student['student_id']}")
            print(f"  Name       : {student['name']}")
            print(f"  Gender     : {student['gender']}")
            print(f"  Email      : {student['email']}")
            print(f"  Phone      : {student['phone']}")

            print("=" * 60)

            input("\n  Press Enter to return...")

            return


    print("\n  ❌ Student profile not found.")

    input("\n  Press Enter to return...")


# ==========================================
# VIEW COURSES
# ==========================================

def view_my_courses(current_user):

    student_id = current_user.get("student_id")

    enrollments = JsonHelper.load_json(
        "enrollments.json"
    )

    courses = JsonHelper.load_json(
        "courses.json"
    )


    table = []


    for enrollment in enrollments:

        if enrollment["student_id"] != student_id:
            continue


        for course in courses:

            if course["course_id"] == enrollment["course_id"]:

                table.append([
                    course["course_id"],
                    course["course_name"],
                    course["credit"],
                    enrollment["enroll_date"]
                ])

                break


    print("\n")
    print("=" * 80)
    print("                         MY COURSES")
    print("=" * 80)


    if not table:

        print("\n  You are not enrolled in any courses.")

    else:

        print()

        print(
            tabulate(
                table,
                headers=[
                    "Course ID",
                    "Course",
                    "Credit",
                    "Enroll Date"
                ],
                tablefmt="rounded_outline"
            )
        )


    print("=" * 80)

    input("\n  Press Enter to return...")


# ==========================================
# VIEW GRADES
# ==========================================

def view_my_grades(current_user):

    student_id = current_user.get("student_id")

    grades = JsonHelper.load_json(
        "grades.json"
    )

    courses = JsonHelper.load_json(
        "courses.json"
    )


    table = []


    for grade in grades:

        if grade["student_id"] != student_id:
            continue


        course_name = "Unknown"


        for course in courses:

            if course["course_id"] == grade["course_id"]:

                course_name = course["course_name"]

                break


        table.append([
            grade["course_id"],
            course_name,
            grade["grade"]
        ])


    print("\n")
    print("=" * 60)
    print("                       MY GRADES")
    print("=" * 60)


    if not table:

        print("\n  No grades found.")

    else:

        print()

        print(
            tabulate(
                table,
                headers=[
                    "Course ID",
                    "Course",
                    "Grade"
                ],
                tablefmt="rounded_outline"
            )
        )


    print("=" * 60)

    input("\n  Press Enter to return...")


# ==========================================
# VIEW ATTENDANCE
# ==========================================

def view_my_attendance(current_user):

    student_id = current_user.get("student_id")

    attendance = JsonHelper.load_json(
        "attendance.json"
    )

    courses = JsonHelper.load_json(
        "courses.json"
    )


    table = []


    for record in attendance:

        if record["student_id"] != student_id:
            continue


        course_name = "Unknown"


        for course in courses:

            if course["course_id"] == record["course_id"]:

                course_name = course["course_name"]

                break


        table.append([
            record["date"],
            record["course_id"],
            course_name,
            record["status"]
        ])


    print("\n")
    print("=" * 75)
    print("                       MY ATTENDANCE")
    print("=" * 75)


    if not table:

        print("\n  No attendance records found.")

    else:

        print()

        print(
            tabulate(
                table,
                headers=[
                    "Date",
                    "Course ID",
                    "Course",
                    "Status"
                ],
                tablefmt="rounded_outline"
            )
        )


    print("=" * 75)

    input("\n  Press Enter to return...")