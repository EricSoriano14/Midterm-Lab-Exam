from src.services.student_service import StudentService
from utils.logger_setup import setup_logger

class StudentInformationSystem:
    def __init__(self):
        self.student_service = StudentService()
        self.logger = setup_logger()

    def display_menu(self):
        print("\n===  Student Information System ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. View Student by ID")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

    def add_student(self):
        print("\n--- Add New Student ---")
        data = {
            "student_id": input("Student ID: "),
            "first_name": input("First Name: "),
            "last_name": input("Last Name: "),
            "course": input("Course: "),
            "year": input("Year: "),
            "email": input("Email: ")
        }
        try:
            student = self.student_service.add_student(data)
            print(" Student added successfully!")
            self.logger.info(f"Added student: {student['student_id']} - {student['first_name']} {student['last_name']}")
        except ValueError as e:
            print(f" {e}")
            self.logger.error(str(e))

    def view_all_students(self):
        print("\n--- All Students ---")
        students = self.student_service.get_all_students()
        if not students:
            print("No student records found.")
        else:
            for s in students:
                print(f"{s['student_id']} | {s['first_name']} {s['last_name']} | {s['course']} | Year {s['year']} | {s['email']}")

    def view_student(self):
        student_id = input("Enter Student ID: ")
        s = self.student_service.get_student(student_id)
        if s:
            print(f"\nStudent ID: {s['student_id']}")
            print(f"Name: {s['first_name']} {s['last_name']}")
            print(f"Course: {s['course']}")
            print(f"Year: {s['year']}")
            print(f"Email: {s['email']}")
        else:
            print(" Student not found.")

    def update_student(self):
        student_id = input("Enter Student ID to update: ")
        update_data = {}
        print("Leave fields blank if you don’t want to change them.")
        fname = input("New First Name: ")
        lname = input("New Last Name: ")
        course = input("New Course: ")
        year = input("New Year: ")
        email = input("New Email: ")

        if fname: update_data["first_name"] = fname
        if lname: update_data["last_name"] = lname
        if course: update_data["course"] = course
        if year: update_data["year"] = year
        if email: update_data["email"] = email

        student = self.student_service.update_student(student_id, update_data)
        if student:
            print(" Student updated successfully!")
            self.logger.info(f"Updated student: {student_id}")
        else:
            print(" Student not found.")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")
        if self.student_service.delete_student(student_id):
            print("🗑️ Student deleted successfully.")
            self.logger.info(f"Deleted student: {student_id}")
        else:
            print(" Student not found.")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-6): ")

            if choice == '1':
                self.add_student()
            elif choice == '2':
                self.view_all_students()
            elif choice == '3':
                self.view_student()
            elif choice == '4':
                self.update_student()
            elif choice == '5':
                self.delete_student()
            elif choice == '6':
                print("Goodbye!")
                break
            else:
                print(" Invalid choice. Please try again.")

if __name__ == "__main__":
    app = StudentInformationSystem()
    app.run()
