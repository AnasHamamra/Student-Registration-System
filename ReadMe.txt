# Student Management System

## Overview

The Student Management System is a desktop application developed using Python and Tkinter that provides a comprehensive solution for managing students, courses, and enrollments. The system supports user authentication and role management, allowing administrators to efficiently handle academic data and generate reports.

## Features

- **User Authentication:** Secure login system with password hashing.
- **Student Management:** Add, update, delete, and view student information.
- **Course Management:** Add, update, delete, and view courses.
- **Enrollment Management:** Enroll students in courses and track their enrollment status and grades.
- **Reports:** Generate reports in PDF or text format for students and courses.
- **Statistics Dashboard:** View summarized system statistics like total students, courses, and enrollments.
- **Role-Based Access:** User roles such as admin to manage permissions.
- **Responsive GUI:** Built with Tkinter for an easy-to-use interface.

## Database

- Uses SQLite database (`students.db`) to store all data.
- Tables include:
  - `users`: Stores user credentials and roles.
  - `students`: Stores student details.
  - `courses`: Stores course information.
  - `enrollments`: Links students to courses with enrollment details.

## Installation and Setup

1. Make sure you have Python 3.x installed.
2. Clone or download the project files.
3. Install required packages if needed (mainly `tkinter` which comes with Python standard library).
4. Run the `database_manager.py` to initialize the database and create default admin user.
5. Run the main application script (e.g., `main.py` or `login.py`) to start the application.

## Usage

- Login using the default credentials:
  - Username: `admin`
  - Password: `admin123`
- Create new users from the login screen if needed.
- Manage students and courses from the main dashboard.
- Enroll students in courses and track their progress.
- Generate and save reports as PDF or text files.
- View system statistics anytime from the menu.

## Project Structure

- `database_manager.py`: Manages database connection, schema creation, and user verification.
- `student_manager.py`: Handles student-related CRUD operations.
- `course_manager.py`: Handles course-related CRUD operations and enrollments.
- `report_generator.py`: Generates reports for students and courses.
- `management_windows.py`: Contains GUI windows for managing students, courses, and enrollments.
- `main.py` or `login.py`: Main application entry point with login and dashboard.

## Technologies Used

- Python 3.x
- Tkinter for GUI
- SQLite for database
- hashlib for password hashing

## Future Improvements

- Add role-based access control with multiple user roles.
- Implement advanced search and filtering.
- Add export/import functionality for database.
- Improve UI design and usability.
- Add email notifications for enrollment status.

## License

This project is open-source and free to use.

---

If you have any questions or want to contribute, feel free to contact the project maintainer.

