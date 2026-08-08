class Student:

    def __init__(
        self,
        student_id,
        name,
        gender,
        email,
        phone
    ):

        self.student_id = student_id
        self.name = name
        self.gender = gender
        self.email = email
        self.phone = phone



    def to_dict(self):

        return {
            "student_id": self.student_id,
            "name": self.name,
            "gender": self.gender,
            "email": self.email,
            "phone": self.phone
        }



    @staticmethod
    def from_dict(data):

        return Student(
            data["student_id"],
            data["name"],
            data["gender"],
            data["email"],
            data["phone"]
        )