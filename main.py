from service.auth_service import AuthService
from menu.admin_menu import admin_menu
from menu.studentMenu import student_menu
def main():

    auth = AuthService()

    while True:
        print("\n--------------------------------------------------------------")
        print("              [WELCOME TO STUDENT MANAGEMENT SYSTEM]")
        print("\n--------------------------------------------------------------")
        user = auth.login()

        if user is None:
            continue

        if user["role"] == "admin":
            admin_menu()

        elif user["role"] == "student":
            student_menu(user)

if __name__ == "__main__":
    main()