class Course:

    def __init__(self, course_id, course_name, credit, description):
        self.course_id = course_id
        self.course_name = course_name
        self.credit = credit
        self.description = description

    def to_dict(self):
        return {
            "course_id": self.course_id,
            "course_name": self.course_name,
            "credit": self.credit,
            "description": self.description
        }

    @staticmethod
    def from_dict(data):
        return Course(
            data["course_id"],
            data["course_name"],
            data["credit"],
            data["description"]
        )