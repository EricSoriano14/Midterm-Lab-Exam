import datetime

class Student:
    def __init__(self, student_id, first_name, last_name, course, year, email):
        self.student_id = student_id
        self.first_name = first_name
        self.last_name = last_name
        self.course = course
        self.year = year
        self.email = email
        self.created_at = datetime.datetime.now().isoformat()
        self.updated_at = None

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "course": self.course,
            "year": self.year,
            "email": self.email,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }
