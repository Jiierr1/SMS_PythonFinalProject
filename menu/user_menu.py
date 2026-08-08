from service.user_service import UserService


user_service = UserService()


def user_management_menu():

    while True:

        print("\n")
        print("=" * 55)
        print("                 USER MANAGEMENT")
        print("=" * 55)

        print("1. Create Student User")
        print("2. Create Admin User")
        print("3. View Users")
        print("4. Search User")
        print("5. Update Password")
        print("6. Delete Student User")
        print("7. Delete Admin User")
        print("0. Back")

        print("=" * 55)

        choice = input(
            "Choose: "
        )

        # ==========================
        # CREATE STUDENT
        # ==========================

        if choice == "1":

            print("\n===== CREATE STUDENT USER =====")

            username = input(
                "Username: "
            )

            password = input(
                "Password: "
            )

            student_id = input(
                "Student ID: "
            )

            success = user_service.create_student_user(
                username,
                password,
                student_id
            )

            if success:

                print(
                    "Student user created successfully."
                )

        # ==========================
        # CREATE ADMIN
        # ==========================

        elif choice == "2":

            print("\n===== CREATE ADMIN USER =====")

            username = input(
                "Username: "
            )

            password = input(
                "Password: "
            )

            success = user_service.create_admin_user(
                username,
                password
            )

            if success:

                print(
                    "Admin user created successfully."
                )

        # ==========================
        # VIEW
        # ==========================

        elif choice == "3":

            print("\n===== ALL USERS =====")

            user_service.view_users()

        # ==========================
        # SEARCH
        # ==========================

        elif choice == "4":

            print("\n===== SEARCH USER =====")

            username = input(
                "Enter Username: "
            )

            user = user_service.find_by_username(
                username
            )

            if user:

                print("\nUser Found")
                print("-" * 35)

                print(
                    "ID        :",
                    user["id"]
                )

                print(
                    "Username  :",
                    user["username"]
                )

                print(
                    "Role      :",
                    user["role"]
                )

                print(
                    "Student ID:",
                    user.get(
                        "student_id"
                    ) or "-"
                )

            else:

                print(
                    "User not found."
                )

        # ==========================
        # UPDATE PASSWORD
        # ==========================

        elif choice == "5":

            print("\n===== UPDATE PASSWORD =====")

            username = input(
                "Username: "
            )

            new_password = input(
                "New Password: "
            )

            user_service.update_password(
                username,
                new_password
            )

        # ==========================
        # DELETE STUDENT
        # ==========================

        elif choice == "6":

            print("\n===== DELETE STUDENT USER =====")

            student_id = input(
                "Student ID: "
            )

            confirm = input(
                "Are you sure? (y/n): "
            ).lower()

            if confirm == "y":

                user_service.delete_user_by_student(
                    student_id
                )

            else:

                print(
                    "Delete cancelled."
                )

        # ==========================
        # DELETE ADMIN
        # ==========================

        elif choice == "7":

            print("\n===== DELETE ADMIN USER =====")

            username = input(
                "Admin Username: "
            )

            confirm = input(
                "Are you sure? (y/n): "
            ).lower()

            if confirm == "y":

                user_service.delete_admin(
                    username
                )

            else:

                print(
                    "Delete cancelled."
                )

        # ==========================
        # BACK
        # ==========================

        elif choice == "0":

            print(
                "Returning..."
            )

            break

        else:

            print(
                "Invalid choice."
            )