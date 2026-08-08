from utils.json_helper import JsonHelper

class AuthService:

    def login(self):

        users = JsonHelper.load_json("users.json")
        print("\n==================== LOGIN ====================")
        username = input("\tUsername : ")

        password = input("\tPassword : ")

        for user in users:

            if user["username"] == username and user["password"] == password:
                print("\nLogin Successful\n")
                return user

        print("\nWrong username or password.\n")
        return None