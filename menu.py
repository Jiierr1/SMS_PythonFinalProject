from service.attendance_service import AttendanceService
from service.report_service import ReportService
from service.student_service import StudentService
from service.course_service import CourseService
from service.enrollment_service import EnrollmentService
from service.grade_service import GradeService
def admin_menu():
    while True:
        print("\n--------------------------------------------------------------")
        print("              [WELCOME TO STUDENT MANAGEMENT SYSTEM]")
        print("\n--------------------------------------------------------------")
        print("                                                                 ")
        print("                        [ADMIN MENU]                            ")
        print("\n--------------------------------------------------------------")
        print("                                                                 ")
        print("|                [1.] Student Management                     |")
        print("|                [2.] Course Management                      |")
        print("|                [3.] Enrollment                             |")
        print("|                [4.] Grade                                  |")
        print("|                [5.] Attendance                             |")
        print("|                [6.] Reports                                |")
        print("|                [7.] Logout                                 |")
        print("|                [8.] Exit                                   |")
        print("\n--------------------------------------------------------------")

        choice = input("Choose: ")

        if choice == "1":
            print("                        [STUDENT MANAGEMENT]                            ")
            StudentService.student_management_menu()
        elif choice == "2":
            print("                        [COURSE MANAGEMENT]                            ")
            CourseService.course_management_menu()
        elif choice == "3":
            print("                        [ENROLLMENT]                            ")
            EnrollmentService.enrollment_management_menu()
        elif choice == "4":
            print("                        [GRADE MANAGEMENT]                            ")
            GradeService.grade_management_menu()
        elif choice == "5":
            print("                        [ATTENDANCE MANAGEMENT]                            ")
            AttendanceService.attendance_management_menu()
        elif choice == "6":
            print("                        [REPORTS]                            ")
            ReportService.report_menu()
        elif choice == "7":
            print("Logging out...")
            break
        elif choice == "8":
            print("===========================[Goodbye!]=========================================")
            exit()
        else:
            print("===========================Invalid choice.====================================")
