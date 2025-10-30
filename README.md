#  Student Information System

A modular and cloud-ready **Student Information System (SIS)** built using Python.  
This system allows users to **add, view, update, and delete student records** while implementing **configuration management, logging, and clean architecture**.

---

##  Project Overview

The Student Information System (SIS) is designed to demonstrate:
- Modular programming concepts  
- Configuration management using JSON  
- Error handling and logging system  
- GitHub integration for collaboration and version control  

This project follows cloud-ready design principles, ensuring maintainability, scalability, and reusability.

---

##  Project Structure


---

##  Features

Add new student records  
View all student records  
Search student by ID  
Update existing student details  
Delete student records  
Save data in `students.json`  
Log all system activities and errors  
Modular and maintainable architecture  

---

##  Cloud-Ready Architecture

| Component | Description |
|------------|--------------|
| **Modular Code Structure** | Code is organized into models, services, and utils — following clean architecture principles. |
| **Configuration Management** | System configurations are stored in `config/config.json`, making it easy to adjust without editing code. |
| **Error Handling** | Try/except blocks and safe file handling to avoid runtime crashes. |
| **Logging System** | All operations (add, update, delete, errors) are logged automatically in `logs/app.log`. |

---

## How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/student-info-system.git
   cd student-info-system

python src/main.py

===  Student Information System ===
1. Add Student
2. View All Students
3. View Student by ID
4. Update Student
5. Delete Student
6. Exit
