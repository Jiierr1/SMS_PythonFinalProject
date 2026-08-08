class Attendance:

    def __init__(self, student_id, course_id, date, status):
        self.student_id = student_id
        self.course_id = course_id
        self.date = date
        self.status = status

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "course_id": self.course_id,
            "date": self.date,
            "status": self.status
        }

    @staticmethod
    def from_dict(data):
        return Attendance(
            data["student_id"],
            data["course_id"],
            data["date"],
            data["status"]
        )