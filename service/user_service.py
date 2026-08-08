from models.user import User
from utils.json_helper import JsonHelper


class UserService:

    FILE_NAME = "users.json"


    def __init__(self):

        self.users = JsonHelper.load_json(
            self.FILE_NAME
        )



    def save(self):

        JsonHelper.save_json(
            self.FILE_NAME,
            self.users
        )



    # CREATE

    def create_student_user(
            self,
            username,
            password,
            student_id
    ):


        for user in self.users:

            if user["username"] == username:

                print(
                    "Username already exists"
                )

                return False



        user = User(

            len(self.users)+1,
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




    # READ

    def view_users(self):

        for user in self.users:

            print(
                user
            )



    # SEARCH

    def find_by_username(
            self,
            username
    ):

        for user in self.users:

            if user["username"] == username:

                return user


        return None




    # UPDATE PASSWORD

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
                "Password updated"
            )

        else:

            print(
                "User not found"
            )



    # DELETE

    def delete_user_by_student(
            self,
            student_id
    ):


        self.users = [

            user for user in self.users

            if user.get("student_id") != student_id

        ]


        self.save()