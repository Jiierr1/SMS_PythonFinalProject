class Enrollment:

    def __init__(self, student_id, course_id, enroll_date):
        self.student_id = student_id
        self.course_id = course_id
        self.enroll_date = enroll_date

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "course_id": self.course_id,
            "enroll_date": self.enroll_date
        }

    @staticmethod
    def from_dict(data):
        return Enrollment(
            data["student_id"],
            data["course_id"],
            data["enroll_date"]
        )