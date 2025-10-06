import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from database_manager import DatabaseManager
from student_manager import StudentManager
from course_manager import CourseManager
from report_generator import ReportGenerator
from management_windows import (
    StudentManagementWindow,
    CourseManagementWindow,
    AddStudentDialog,
    AddCourseDialog,
    EnrollStudentDialog
)
class LoginWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("نظام إدارة الطلاب - تسجيل الدخول")
        self.root.geometry("400x300")
        self.root.resizable(True, True)
        self.center_window()
        self.db = DatabaseManager()
        self.current_user = None
        self.create_login_interface()
    def center_window(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    def create_login_interface(self):
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        title_label = ttk.Label(main_frame, text="Student Management System", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        ttk.Label(main_frame, text="Username:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.username_var = tk.StringVar()
        self.username_entry = ttk.Entry(main_frame, textvariable=self.username_var, width=25)
        self.username_entry.grid(row=1, column=1, pady=5, padx=(10, 0))
        ttk.Label(main_frame, text="Password:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(main_frame, textvariable=self.password_var, 
                                       show="*", width=25)
        self.password_entry.grid(row=2, column=1, pady=5, padx=(10, 0))
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=20)
        login_btn = ttk.Button(button_frame, text="Login", command=self.login)
        login_btn.grid(row=0, column=0, padx=5)
        create_user_btn = ttk.Button(button_frame, text="Create User", command=self.create_user)
        create_user_btn.grid(row=0, column=1, padx=5)
        self.root.bind('<Return>', lambda event: self.login())
        self.username_entry.focus()
        info_label = ttk.Label(main_frame, text="Default User: admin / admin123", 
                              font=("Arial", 9), foreground="gray")
        info_label.grid(row=4, column=0, columnspan=2, pady=10)
    def login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()
        if not username or not password:
            messagebox.showerror("Error", "Please enter username and password")
            return
        user = self.db.verify_user(username, password)
        if user:
            self.current_user = user
            self.root.destroy()
            self.open_main_window()
        else:
            messagebox.showerror("Error", "Invalid username or password")
            self.password_var.set("")
    def create_user(self):
        dialog = CreateUserDialog(self.root, self.db)
        self.root.wait_window(dialog.dialog)
    def open_main_window(self):
        main_app = MainApplication(self.current_user)
        main_app.run()
    def run(self):
        self.root.mainloop()
class CreateUserDialog:
    def __init__(self, parent, db):
        self.db = db
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Create New User")
        self.dialog.geometry("350x250")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        self.create_interface()
        self.dialog.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() // 2) - (self.dialog.winfo_width() // 2)
        y = parent.winfo_y() + (parent.winfo_height() // 2) - (self.dialog.winfo_height() // 2)
        self.dialog.geometry(f"+{x}+{y}")
    def create_interface(self):
        main_frame = ttk.Frame(self.dialog, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        ttk.Label(main_frame, text="Username:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.username_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.username_var, width=25).grid(row=0, column=1, pady=5, padx=(10, 0))
        ttk.Label(main_frame, text="Password:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.password_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.password_var, show="*", width=25).grid(row=1, column=1, pady=5, padx=(10, 0))
        ttk.Label(main_frame, text="Full Name:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.fullname_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.fullname_var, width=25).grid(row=2, column=1, pady=5, padx=(10, 0))
        ttk.Label(main_frame, text="Email:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.email_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.email_var, width=25).grid(row=3, column=1, pady=5, padx=(10, 0))
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=20)
        ttk.Button(button_frame, text="Create", command=self.create_user).grid(row=0, column=0, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.dialog.destroy).grid(row=0, column=1, padx=5)
    def create_user(self):
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()
        fullname = self.fullname_var.get().strip()
        email = self.email_var.get().strip()
        if not all([username, password, fullname]):
            messagebox.showerror("Error", "Please fill all required fields")
            return
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            password_hash = self.db.hash_password(password)
            cursor.execute('''
                INSERT INTO users (username, password_hash, full_name, email, role)
                VALUES (?, ?, ?, ?, ?)
            ''', (username, password_hash, fullname, email, "admin"))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "User created successfully")
            self.dialog.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create user: {str(e)}")
class MainApplication:
    def __init__(self, user):
        self.user = user
        self.root = tk.Tk()
        self.root.title(f"Student Management System - Welcome {user['full_name']}")
        self.root.geometry("1000x700")
        self.student_manager = StudentManager()
        self.course_manager = CourseManager()
        self.report_generator = ReportGenerator()
        self.create_main_interface()
    def create_main_interface(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        student_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Students", menu=student_menu)
        student_menu.add_command(label="Manage Students", command=self.open_student_management)
        course_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Courses", menu=course_menu)
        course_menu.add_command(label="Manage Courses", command=self.open_course_management)
        course_menu.add_separator()
        course_menu.add_command(label="Enroll Student", command=self.enroll_student)
        report_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Reports", menu=report_menu)
        report_menu.add_command(label="Students Report", command=self.generate_students_report)
        report_menu.add_command(label="Courses Report", command=self.generate_courses_report)
        report_menu.add_command(label="Statistics", command=self.show_statistics)
        system_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="System", menu=system_menu)
        system_menu.add_command(label="Logout", command=self.logout)
        self.create_dashboard()
    def create_dashboard(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        title_label = ttk.Label(main_frame, text="Student Management System Dashboard", 
                               font=("Arial", 18, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        self.create_stats_cards(main_frame)
        self.create_quick_actions(main_frame)
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
    def create_stats_cards(self, parent):
        stats_frame = ttk.LabelFrame(parent, text="System Statistics", padding="10")
        stats_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        stats = self.report_generator.get_statistics()
        student_frame = ttk.Frame(stats_frame)
        student_frame.grid(row=0, column=0, padx=10, pady=5)
        ttk.Label(student_frame, text="Students", font=("Arial", 12, "bold")).pack()
        ttk.Label(student_frame, text=f"Active: {stats['active_students']}", font=("Arial", 10)).pack()
        ttk.Label(student_frame, text=f"Total: {stats['total_students']}", font=("Arial", 10)).pack()
        course_frame = ttk.Frame(stats_frame)
        course_frame.grid(row=0, column=1, padx=10, pady=5)
        ttk.Label(course_frame, text="Courses", font=("Arial", 12, "bold")).pack()
        ttk.Label(course_frame, text=f"Active: {stats['active_courses']}", font=("Arial", 10)).pack()
        ttk.Label(course_frame, text=f"Total: {stats['total_courses']}", font=("Arial", 10)).pack()
        enrollment_frame = ttk.Frame(stats_frame)
        enrollment_frame.grid(row=0, column=2, padx=10, pady=5)
        ttk.Label(enrollment_frame, text="Enrollments", font=("Arial", 12, "bold")).pack()
        ttk.Label(enrollment_frame, text=f"Active: {stats['active_enrollments']}", font=("Arial", 10)).pack()
        ttk.Label(enrollment_frame, text=f"Total: {stats['total_enrollments']}", font=("Arial", 10)).pack()
    def create_quick_actions(self, parent):
        actions_frame = ttk.LabelFrame(parent, text="Quick Actions", padding="10")
        actions_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        ttk.Button(actions_frame, text="Enroll Student", 
           command=self.enroll_student).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(actions_frame, text="Manage Students", 
                  command=self.open_student_management).grid(row=1, column=0, padx=5, pady=5)
        ttk.Button(actions_frame, text="Manage Courses", 
                  command=self.open_course_management).grid(row=1, column=1, padx=5, pady=5)
        ttk.Button(actions_frame, text="Generate Reports", 
                  command=self.generate_students_report).grid(row=1, column=2, padx=5, pady=5)
    def add_student(self):
        dialog = AddStudentDialog(self.root, self.student_manager)
        self.root.wait_window(dialog.dialog)
        self.create_dashboard()
    def add_course(self):
        dialog = AddCourseDialog(self.root, self.course_manager)
        self.root.wait_window(dialog.dialog)
        self.create_dashboard()
    def enroll_student(self):
        dialog = EnrollStudentDialog(self.root, self.course_manager, self.student_manager)
        self.root.wait_window(dialog.dialog)
    def open_student_management(self):
        StudentManagementWindow(self.root, self.student_manager)
    def open_course_management(self):
        CourseManagementWindow(self.root, self.course_manager)
    def generate_students_report(self):
        try:
            choice = messagebox.askyesnocancel("Report Type", 
                                             "Choose report format:\nYes = PDF\nNo = Text\nCancel = Cancel")

            if choice is None:
                return
            if choice:
                filename = filedialog.asksaveasfilename(
                    defaultextension=".pdf",
                    filetypes=[("PDF files", "*.pdf")],
                    title="Save Students Report"
                )
                if filename:
                    self.report_generator.generate_students_report_pdf(filename)
                    messagebox.showinfo("Success", f"Students report saved as {filename}")
            else:
                filename = filedialog.asksaveasfilename(
                    defaultextension=".txt",
                    filetypes=[("Text files", "*.txt")],
                    title="Save Students Report"
                )
                if filename:
                    self.report_generator.generate_students_report_text(filename)
                    messagebox.showinfo("Success", f"Students report saved as {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate report: {str(e)}")
    def generate_courses_report(self):
        try:
            choice = messagebox.askyesnocancel("Report Type", 
                                             "Choose report format:\nYes = PDF\nNo = Text\nCancel = Cancel")

            if choice is None:
                return
            if choice:
                filename = filedialog.asksaveasfilename(
                    defaultextension=".pdf",
                    filetypes=[("PDF files", "*.pdf")],
                    title="Save Courses Report"
                )
                if filename:
                    self.report_generator.generate_courses_report_pdf(filename)
                    messagebox.showinfo("Success", f"Courses report saved as {filename}")
            else:
                filename = filedialog.asksaveasfilename(
                    defaultextension=".txt",
                    filetypes=[("Text files", "*.txt")],
                    title="Save Courses Report"
                )
                if filename:
                    self.report_generator.generate_courses_report_text(filename)
                    messagebox.showinfo("Success", f"Courses report saved as {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate report: {str(e)}")
    def show_statistics(self):
        stats = self.report_generator.get_statistics()
        stats_window = tk.Toplevel(self.root)
        stats_window.title("System Statistics")
        stats_window.geometry("400x300")
        stats_window.transient(self.root)
        main_frame = ttk.Frame(stats_window, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        ttk.Label(main_frame, text="System Statistics", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=(0, 20))
        ttk.Label(main_frame, text="Students:", font=("Arial", 12, "bold")).grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Label(main_frame, text=f"Active: {stats['active_students']}, Total: {stats['total_students']}").grid(row=1, column=1, sticky=tk.W, pady=5)
        ttk.Label(main_frame, text="Courses:", font=("Arial", 12, "bold")).grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Label(main_frame, text=f"Active: {stats['active_courses']}, Total: {stats['total_courses']}").grid(row=2, column=1, sticky=tk.W, pady=5)
        ttk.Label(main_frame, text="Enrollments:", font=("Arial", 12, "bold")).grid(row=3, column=0, sticky=tk.W, pady=5)
        ttk.Label(main_frame, text=f"Active: {stats['active_enrollments']}, Total: {stats['total_enrollments']}").grid(row=3, column=1, sticky=tk.W, pady=5)
    def logout(self):
        self.root.destroy()
        login_app = LoginWindow()
        login_app.run()
    def run(self):
        self.root.mainloop()
if __name__ == "__main__":
    app = LoginWindow()
    app.run()

