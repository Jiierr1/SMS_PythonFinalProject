class User:

    def __init__(
        self,
        id,
        username,
        password,
        role,
        student_id=None
    ):
        self.id = id
        self.username = username
        self.password = password
        self.role = role
        self.student_id = student_id


    def to_dict(self):

        return {
            "id": self.id,
            "username": self.username,
            "password": self.password,
            "role": self.role,
            "student_id": self.student_id
        }


    @staticmethod
    def from_dict(data):

        return User(
            data["id"],
            data["username"],
            data["password"],
            data["role"],
            data.get("student_id")
        )