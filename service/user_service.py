from models.user import User
from utils.json_helper import JsonHelper
from tabulate import tabulate


class UserService:

    FILE_NAME = "users.json"

    def __init__(self):

        self.users = JsonHelper.load_json(
            self.FILE_NAME
        )

    # ==========================
    # SAVE
    # ==========================

    def save(self):

        JsonHelper.save_json(
            self.FILE_NAME,
            self.users
        )

    # ==========================
    # CREATE STUDENT USER
    # ==========================

    def create_student_user(
        self,
        username,
        password,
        student_id
    ):

        # Check username
        for user in self.users:

            if user["username"] == username:

                print(
                    "Username already exists."
                )

                return False

        # Check student ID
        for user in self.users:

            if user.get("student_id") == student_id:

                print(
                    "This student already has a user account."
                )

                return False

        user = User(
            len(self.users) + 1,
            username,
            password,
            "student",
            student_id
        )

        self.users.append(
            user.to_dict()
        )

        self.save()

        return True

    # ==========================
    # CREATE ADMIN USER
    # ==========================

    def create_admin_user(
        self,
        username,
        password
    ):

        # Check username
        for user in self.users:

            if user["username"] == username:

                print(
                    "Username already exists."
                )

                return False

        user = User(
            len(self.users) + 1,
            username,
            password,
            "admin",
            None
        )

        self.users.append(
            user.to_dict()
        )

        self.save()

        return True

    # ==========================
    # VIEW USERS
    # ==========================

    def view_users(self):

        if not self.users:

            print(
                "No users found."
            )

            return

        table = []

        for user in self.users:

            table.append([
                user["id"],
                user["username"],
                user["role"],
                user.get(
                    "student_id",
                    "-"
                ) or "-"
            ])

        print(
            tabulate(
                table,
                headers=[
                    "ID",
                    "Username",
                    "Role",
                    "Student ID"
                ],
                tablefmt="grid"
            )
        )

    # ==========================
    # SEARCH USER
    # ==========================

    def find_by_username(
        self,
        username
    ):

        for user in self.users:

            if user["username"] == username:

                return user

        return None

    # ==========================
    # UPDATE PASSWORD
    # ==========================

    def update_password(
        self,
        username,
        new_password
    ):

        user = self.find_by_username(
            username
        )

        if user:

            user["password"] = new_password

            self.save()

            print(
                "Password updated successfully."
            )

            return True

        else:

            print(
                "User not found."
            )

            return False

    # ==========================
    # DELETE USER BY STUDENT
    # ==========================

    def delete_user_by_student(
        self,
        student_id
    ):

        user = None

        for item in self.users:

            if item.get(
                "student_id"
            ) == student_id:

                user = item
                break

        if not user:

            print(
                "Student user not found."
            )

            return False

        self.users.remove(user)

        self.save()

        print(
            "Student user deleted successfully."
        )

        return True

    # ==========================
    # DELETE ADMIN
    # ==========================

    def delete_admin(
        self,
        username
    ):

        user = self.find_by_username(
            username
        )

        if not user:

            print(
                "User not found."
            )

            return False

        if user["role"] != "admin":

            print(
                "This user is not an admin."
            )

            return False

        self.users.remove(user)

        self.save()

        print(
            "Admin user deleted successfully."
        )

        return True