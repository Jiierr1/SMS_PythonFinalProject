from utils.json_helper import JsonHelper
from tabulate import tabulate


class ReportService:

    STUDENT_FILE = "students.json"
    COURSE_FILE = "courses.json"
    ENROLLMENT_FILE = "enrollments.json"
    GRADE_FILE = "grades.json"
    ATTENDANCE_FILE = "attendance.json"

    def __init__(self):

        self.students = JsonHelper.load_json(
            self.STUDENT_FILE
        )

        self.courses = JsonHelper.load_json(
            self.COURSE_FILE
        )

        self.enrollments = JsonHelper.load_json(
            self.ENROLLMENT_FILE
        )

        self.grades = JsonHelper.load_json(
            self.GRADE_FILE
        )

        self.attendance = JsonHelper.load_json(
            self.ATTENDANCE_FILE
        )

    # ==========================
    # TOTAL STUDENTS
    # ==========================

    def total_students(self):

        total = len(self.students)

        print("\n==============================")
        print("       TOTAL STUDENTS")
        print("==============================")
        print(f"Total Students: {total}")

    # ==========================
    # TOTAL COURSES
    # ==========================

    def total_courses(self):

        total = len(self.courses)

        print("\n==============================")
        print("        TOTAL COURSES")
        print("==============================")
        print(f"Total Courses: {total}")

    # ==========================
    # TOTAL ENROLLMENTS
    # ==========================

    def total_enrollments(self):

        total = len(self.enrollments)

        print("\n==============================")
        print("      TOTAL ENROLLMENTS")
        print("==============================")
        print(f"Total Enrollments: {total}")

    # ==========================
    # STUDENTS PER COURSE
    # ==========================

    def students_per_course(self):

        if not self.courses:

            print("No courses found.")
            return

        table = []

        for course in self.courses:

            course_id = course["course_id"]

            count = 0

            for enrollment in self.enrollments:

                if enrollment["course_id"] == course_id:
                    count += 1

            table.append([
                course_id,
                course["course_name"],
                count
            ])

        print("\n========== STUDENTS PER COURSE ==========")

        print(
            tabulate(
                table,
                headers=[
                    "Course ID",
                    "Course",
                    "Students"
                ],
                tablefmt="grid"
            )
        )

    # ==========================
    # STUDENT GRADES
    # ==========================

    def grade_summary(self):

        if not self.grades:

            print("No grades found.")
            return

        table = []

        for grade in self.grades:

            student_name = "Unknown"
            course_name = "Unknown"

            # Find student
            for student in self.students:

                if student["student_id"] == grade["student_id"]:

                    student_name = student["name"]
                    break

            # Find course
            for course in self.courses:

                if course["course_id"] == grade["course_id"]:

                    course_name = course["course_name"]
                    break

            table.append([
                grade["student_id"],
                student_name,
                grade["course_id"],
                course_name,
                grade["grade"]
            ])

        print("\n========== GRADE SUMMARY ==========")

        print(
            tabulate(
                table,
                headers=[
                    "Student ID",
                    "Student",
                    "Course ID",
                    "Course",
                    "Grade"
                ],
                tablefmt="grid"
            )
        )

    # ==========================
    # AVERAGE GRADE
    # ==========================

    def average_grade(self):

        if not self.grades:

            print("No grades found.")
            return

        total = 0
        count = 0

        for grade in self.grades:

            try:

                value = float(grade["grade"])

                total += value
                count += 1

            except ValueError:

                continue

        if count == 0:

            print("No numeric grades found.")
            return

        average = total / count

        print("\n==============================")
        print("        AVERAGE GRADE")
        print("==============================")
        print(f"Average Grade: {average:.2f}")

    # ==========================
    # ATTENDANCE SUMMARY
    # ==========================

    def attendance_summary(self):

        if not self.attendance:

            print("No attendance records found.")
            return

        present = 0
        absent = 0
        late = 0

        for record in self.attendance:

            status = record["status"].lower()

            if status == "present":
                present += 1

            elif status == "absent":
                absent += 1

            elif status == "late":
                late += 1

        table = [
            ["Present", present],
            ["Absent", absent],
            ["Late", late]
        ]

        print("\n========== ATTENDANCE SUMMARY ==========")

        print(
            tabulate(
                table,
                headers=[
                    "Status",
                    "Count"
                ],
                tablefmt="grid"
            )
        )

    # ==========================
    # DAILY ATTENDANCE
    # ==========================

    def daily_report(self):

        date = input(
            "Enter date (YYYY-MM-DD): "
        )

        records = []

        for attendance in self.attendance:

            if attendance["date"] == date:

                student_name = "Unknown"

                for student in self.students:

                    if student["student_id"] == attendance["student_id"]:

                        student_name = student["name"]
                        break

                records.append([
                    attendance["student_id"],
                    student_name,
                    attendance["course_id"],
                    attendance["status"]
                ])

        if not records:

            print("No attendance found for this date.")
            return

        print(f"\n========== ATTENDANCE {date} ==========")

        print(
            tabulate(
                records,
                headers=[
                    "Student ID",
                    "Student",
                    "Course ID",
                    "Status"
                ],
                tablefmt="grid"
            )
        )

    # ==========================
    # MONTHLY ATTENDANCE
    # ==========================

    def monthly_report(self):

        month = input(
            "Enter month (YYYY-MM): "
        )

        records = []

        for attendance in self.attendance:

            if attendance["date"].startswith(month):

                student_name = "Unknown"

                for student in self.students:

                    if student["student_id"] == attendance["student_id"]:

                        student_name = student["name"]
                        break

                records.append([
                    attendance["date"],
                    attendance["student_id"],
                    student_name,
                    attendance["course_id"],
                    attendance["status"]
                ])

        if not records:

            print("No attendance found.")
            return

        print(
            f"\n========== ATTENDANCE {month} =========="
        )

        print(
            tabulate(
                records,
                headers=[
                    "Date",
                    "Student ID",
                    "Student",
                    "Course ID",
                    "Status"
                ],
                tablefmt="grid"
            )
        )

    # ==========================
# SHOW ALL REPORTS
# ==========================

    def show_all_reports(self):

        print("\n")
        print("=" * 70)
        print("                    ALL REPORTS")
        print("=" * 70)

        # 1. Total Students
        self.total_students()

        # 2. Total Courses
        self.total_courses()

        # 3. Total Enrollments
        self.total_enrollments()

        # 4. Students Per Course
        self.students_per_course()

        # 5. Grade Summary
        self.grade_summary()

        # 6. Average Grade
        self.average_grade()

        # 7. Attendance Summary
        self.attendance_summary()

        print("\n")
        print("=" * 70)
        print("                 END OF ALL REPORTS")
        print("=" * 70)



        # menu
    def report_menu():

        service = ReportService()

        while True:

            print("\n--------------------------------------------------------------")
            print("                         [REPORT MENU]")
            print("--------------------------------------------------------------")

            print("|            [1.] Total Students                              |")
            print("|            [2.] Total Courses                               |")
            print("|            [3.] Total Enrollments                           |")
            print("|            [4.] Students Per Course                         |")
            print("|            [5.] Grade Summary                               |")
            print("|            [6.] Average Grade                               |")
            print("|            [7.] Attendance Summary                          |")
            print("|            [8.] Daily Attendance                            |")
            print("|            [9.] Monthly Attendance                          |")
            print("|            [10.] Show All Reports                           |")
            print("|            [11.] Back                                       |")

            print("--------------------------------------------------------------")

            choice = input("Choose: ")

            if choice == "1":

                service.total_students()

            elif choice == "2":

                service.total_courses()

            elif choice == "3":

                service.total_enrollments()

            elif choice == "4":

                service.students_per_course()

            elif choice == "5":

                service.grade_summary()

            elif choice == "6":

                service.average_grade()

            elif choice == "7":

                service.attendance_summary()

            elif choice == "8":

                service.daily_report()

            elif choice == "9":

                service.monthly_report()

            elif choice == "10":

                service.show_all_reports()

            elif choice == "11":

                break

            else:

                print("Invalid choice.")