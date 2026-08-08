from service.attendance_service import AttendanceService
from service.report_service import ReportService
from service.student_service import StudentService
from service.course_service import CourseService
from service.enrollment_service import EnrollmentService
from service.grade_service import GradeService
from menu.user_menu import user_management_menu
def admin_menu():
    while True:
        print("                                                                 ")
        print("                        [ADMIN MENU]                            ")
        print("\n--------------------------------------------------------------")
        print("                                                                 ")
        print("|                [1.] User Management                        |")
        print("|                [2.] Student Management                     |")
        print("|                [3.] Course Management                      |")
        print("|                [4.] Enrollment                             |")
        print("|                [5.] Grade                                  |")
        print("|                [6.] Attendance                             |")
        print("|                [7.] Reports                                |")
        print("|                [8.] Logout                                 |")
        print("|                [9.] Exit                                   |")
        print("\n--------------------------------------------------------------")

        choice = input("Choose: ")

        if choice == "1":
            print("                        [USER MANAGEMENT]                            ")
            user_management_menu()
        elif choice == "2":
            print("                        [STUDENT MANAGEMENT]                            ")
            StudentService.student_management_menu()
        elif choice == "3":
            print("                        [COURSE MANAGEMENT]                            ")
            CourseService.course_management_menu()
        elif choice == "4":
            print("                        [ENROLLMENT]                            ")
            EnrollmentService.enrollment_management_menu()
        elif choice == "5":
            print("                        [GRADE MANAGEMENT]                            ")
            GradeService.grade_management_menu()
        elif choice == "6":
            print("                        [ATTENDANCE MANAGEMENT]                            ")
            AttendanceService.attendance_management_menu()
        elif choice == "7":
            print("                        [REPORTS]                            ")
            ReportService.report_menu()
        elif choice == "8":
            print("Logging out...")
            break
        elif choice == "9":
            print("===========================[Goodbye!]=========================================")
            exit()
        else:
            print("===========================Invalid choice.====================================")
