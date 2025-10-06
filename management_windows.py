import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import re

class StudentManagementWindow:
    def __init__(self, parent, student_manager):
        self.parent = parent
        self.student_manager = student_manager
        
        self.window = tk.Toplevel(parent)
        self.window.title("Student Management")
        self.window.geometry("1200x600")
        self.window.transient(parent)
        
        self.create_interface()
        self.load_students()
    
    def create_interface(self):
 
        main_frame = ttk.Frame(self.window, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
   
        search_frame = ttk.LabelFrame(main_frame, text="Search Students", padding="5")
        search_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(search_frame, text="Search:").grid(row=0, column=0, padx=5)
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.grid(row=0, column=1, padx=5)
        search_entry.bind('<KeyRelease>', self.on_search)
        
        ttk.Button(search_frame, text="Clear", command=self.clear_search).grid(row=0, column=2, padx=5)
        ttk.Button(search_frame, text="Refresh", command=self.load_students).grid(row=0, column=3, padx=5)
        
   
        list_frame = ttk.LabelFrame(main_frame, text="Students List", padding="5")
        list_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
        

        columns = ('Student ID', 'First Name', 'Last Name', 'Email', 'Status')
        self.students_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.students_tree.heading(col, text=col)
            self.students_tree.column(col, width=120)
        
  
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.students_tree.yview)
        self.students_tree.configure(yscrollcommand=scrollbar.set)
        
        self.students_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
    
        self.students_tree.bind('<Double-1>', self.on_student_select)
        
      
        details_frame = ttk.LabelFrame(main_frame, text="Student Details", padding="10")
        details_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(5, 0))
        
        self.create_student_form(details_frame)
        
     
        self.window.columnconfigure(0, weight=1)
        self.window.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=2)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
    
    def create_student_form(self, parent):
    
        ttk.Label(parent, text="Student ID:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.student_id_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.student_id_var, width=25).grid(row=0, column=1, pady=2, padx=(5, 0))
        
        ttk.Label(parent, text="First Name:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.first_name_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.first_name_var, width=25).grid(row=1, column=1, pady=2, padx=(5, 0))
        
        ttk.Label(parent, text="Last Name:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.last_name_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.last_name_var, width=25).grid(row=2, column=1, pady=2, padx=(5, 0))
        
        ttk.Label(parent, text="Email:").grid(row=3, column=0, sticky=tk.W, pady=2)
        self.email_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.email_var, width=25).grid(row=3, column=1, pady=2, padx=(5, 0))
        
        ttk.Label(parent, text="Phone:").grid(row=4, column=0, sticky=tk.W, pady=2)
        self.phone_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.phone_var, width=25).grid(row=4, column=1, pady=2, padx=(5, 0))
        
        ttk.Label(parent, text="Date of Birth:").grid(row=5, column=0, sticky=tk.W, pady=2)
        self.dob_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.dob_var, width=25).grid(row=5, column=1, pady=2, padx=(5, 0))
        ttk.Label(parent, text="(YYYY-MM-DD)", font=("Arial", 8)).grid(row=5, column=2, sticky=tk.W, padx=5)
        
        ttk.Label(parent, text="Address:").grid(row=6, column=0, sticky=tk.W, pady=2)
        self.address_var = tk.StringVar()
        address_entry = tk.Text(parent, width=25, height=3)
        address_entry.grid(row=6, column=1, pady=2, padx=(5, 0))
        self.address_text = address_entry
        
        ttk.Label(parent, text="Status:").grid(row=7, column=0, sticky=tk.W, pady=2)
        self.status_var = tk.StringVar(value="active")
        status_combo = ttk.Combobox(parent, textvariable=self.status_var, 
                                   values=["active", "inactive", "graduated"], 
                                   state="readonly", width=22)
        status_combo.grid(row=7, column=1, pady=2, padx=(5, 0))
        

        button_frame = ttk.Frame(parent)
        button_frame.grid(row=8, column=0, columnspan=3, pady=20)
        
        ttk.Button(button_frame, text="Add", command=self.add_student).grid(row=0, column=0, padx=2)
        ttk.Button(button_frame, text="Update", command=self.update_student).grid(row=0, column=1, padx=2)
        ttk.Button(button_frame, text="Delete", command=self.delete_student).grid(row=0, column=2, padx=2)
        ttk.Button(button_frame, text="Clear", command=self.clear_form).grid(row=0, column=3, padx=2)
        
  
        self.selected_student_id = None
    
    def load_students(self):
    
 
        for item in self.students_tree.get_children():
            self.students_tree.delete(item)
        
    
        students = self.student_manager.get_all_students()
        for student in students:
            self.students_tree.insert('', 'end', values=(
                student['student_id'],
                student['first_name'],
                student['last_name'],
                student['email'] or '',
                student['status']
            ))
    
    def on_search(self, event=None):
  
        search_term = self.search_var.get().strip()
        
    
        for item in self.students_tree.get_children():
            self.students_tree.delete(item)
        
        if search_term:
            students = self.student_manager.search_students(search_term)
        else:
            students = self.student_manager.get_all_students()
        
        for student in students:
            self.students_tree.insert('', 'end', values=(
                student['student_id'],
                student['first_name'],
                student['last_name'],
                student['email'] or '',
                student['status']
            ))
    
    def clear_search(self):
   
        self.search_var.set("")
        self.load_students()
    
    def on_student_select(self, event):
    
        selection = self.students_tree.selection()
        if selection:
            item = self.students_tree.item(selection[0])
            values = item['values']
            
        
            student = self.student_manager.get_student_by_id(values[0])

            if student:
                self.load_student_data(student)
    
    def load_student_data(self, student):
     
        self.selected_student_id = student['student_id']
        self.student_id_var.set(student['student_id'])
        self.first_name_var.set(student['first_name'])
        self.last_name_var.set(student['last_name'])
        self.email_var.set(student['email'] or '')
        self.phone_var.set(student['phone'] or '')
        self.dob_var.set(student['date_of_birth'] or '')
        self.address_text.delete('1.0', tk.END)
        self.address_text.insert('1.0', student['address'] or '')
        self.status_var.set(student['status'])
    
    def clear_form(self):
  
        self.selected_student_id = None
        self.student_id_var.set("")
        self.first_name_var.set("")
        self.last_name_var.set("")
        self.email_var.set("")
        self.phone_var.set("")
        self.dob_var.set("")
        self.address_text.delete('1.0', tk.END)
        self.status_var.set("active")
    
    def validate_form(self):

        if not self.student_id_var.get().strip():
            messagebox.showerror("Error", "Student ID is required")
            return False
        
        if not self.first_name_var.get().strip():
            messagebox.showerror("Error", "First name is required")
            return False
        
        if not self.last_name_var.get().strip():
            messagebox.showerror("Error", "Last name is required")
            return False
        
    
        email = self.email_var.get().strip()
        if email and not re.match(r'^[^@]+@[^@]+\.[^@]+$', email):
            messagebox.showerror("Error", "Invalid email format")
            return False
        
   
        dob = self.dob_var.get().strip()
        if dob:
            try:
                datetime.strptime(dob, '%Y-%m-%d')
            except ValueError:
                messagebox.showerror("Error", "Invalid date format. Use YYYY-MM-DD")
                return False
        
        return True
    
    def add_student(self):
   
        if not self.validate_form():
            return
        
        student_data = {
            'student_id': self.student_id_var.get().strip(),
            'first_name': self.first_name_var.get().strip(),
            'last_name': self.last_name_var.get().strip(),
            'email': self.email_var.get().strip(),
            'phone': self.phone_var.get().strip(),
            'date_of_birth': self.dob_var.get().strip(),
            'address': self.address_text.get('1.0', tk.END).strip(),
            'status': self.status_var.get()
        }
        
        success, message = self.student_manager.add_student(student_data)
        if success:
            messagebox.showinfo("Success", message)
            self.clear_form()
            self.load_students()
        else:
            messagebox.showerror("Error", message)
    
    def update_student(self):

        if not self.selected_student_id:
            messagebox.showerror("Error", "Please select a student to update")
            return
        
        if not self.validate_form():
            return
        
        student_data = {
            'first_name': self.first_name_var.get().strip(),
            'last_name': self.last_name_var.get().strip(),
            'email': self.email_var.get().strip(),
            'phone': self.phone_var.get().strip(),
            'date_of_birth': self.dob_var.get().strip(),
            'address': self.address_text.get('1.0', tk.END).strip(),
            'status': self.status_var.get()
        }
        
        success, message = self.student_manager.update_student(self.selected_student_id, student_data)
        if success:
            messagebox.showinfo("Success", message)
            self.load_students()
        else:
            messagebox.showerror("Error", message)
    
    def delete_student(self):
  
        if not self.selected_student_id:
            messagebox.showerror("Error", "Please select a student to delete")
            return
        
        result = messagebox.askyesno("Confirm Delete", 
                                   f"Are you sure you want to delete student {self.selected_student_id}?")
        if result:
            success, message = self.student_manager.delete_student(self.selected_student_id)
            if success:
                messagebox.showinfo("Success", message)
                self.clear_form()
                self.load_students()
            else:
                messagebox.showerror("Error", message)

class CourseManagementWindow:
    def __init__(self, parent, course_manager):
        self.parent = parent
        self.course_manager = course_manager
        
        self.window = tk.Toplevel(parent)
        self.window.title("Course Management")
        self.window.geometry("1200x600")
        self.window.transient(parent)
        
        self.create_interface()
        self.load_courses()
    
    def create_interface(self):
    
    
        main_frame = ttk.Frame(self.window, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
   
        search_frame = ttk.LabelFrame(main_frame, text="Search Courses", padding="5")
        search_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(search_frame, text="Search:").grid(row=0, column=0, padx=5)
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.grid(row=0, column=1, padx=5)
        search_entry.bind('<KeyRelease>', self.on_search)
        
        ttk.Button(search_frame, text="Clear", command=self.clear_search).grid(row=0, column=2, padx=5)
        ttk.Button(search_frame, text="Refresh", command=self.load_courses).grid(row=0, column=3, padx=5)
        
     
        list_frame = ttk.LabelFrame(main_frame, text="Courses List", padding="5")
        list_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
        
   
        columns = ('Course Code', 'Course Name', 'Credits', 'Instructor', 'Status')
        self.courses_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.courses_tree.heading(col, text=col)
            self.courses_tree.column(col, width=120)
        
    
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.courses_tree.yview)
        self.courses_tree.configure(yscrollcommand=scrollbar.set)
        
        self.courses_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
      
        self.courses_tree.bind('<Double-1>', self.on_course_select)
        
    
        details_frame = ttk.LabelFrame(main_frame, text="Course Details", padding="10")
        details_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(5, 0))
        
        self.create_course_form(details_frame)
        
       
        self.window.columnconfigure(0, weight=1)
        self.window.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=2)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
    
    def create_course_form(self, parent):
   
   
        ttk.Label(parent, text="Course Code:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.course_code_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.course_code_var, width=25).grid(row=0, column=1, pady=2, padx=(5, 0))
        
        ttk.Label(parent, text="Course Name:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.course_name_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.course_name_var, width=25).grid(row=1, column=1, pady=2, padx=(5, 0))
        
        ttk.Label(parent, text="Description:").grid(row=2, column=0, sticky=tk.W, pady=2)
        description_text = tk.Text(parent, width=25, height=3)
        description_text.grid(row=2, column=1, pady=2, padx=(5, 0))
        self.description_text = description_text
        
        ttk.Label(parent, text="Credits:").grid(row=3, column=0, sticky=tk.W, pady=2)
        self.credits_var = tk.StringVar(value="3")
        ttk.Entry(parent, textvariable=self.credits_var, width=25).grid(row=3, column=1, pady=2, padx=(5, 0))
        
        ttk.Label(parent, text="Instructor:").grid(row=4, column=0, sticky=tk.W, pady=2)
        self.instructor_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.instructor_var, width=25).grid(row=4, column=1, pady=2, padx=(5, 0))
        
        ttk.Label(parent, text="Semester:").grid(row=5, column=0, sticky=tk.W, pady=2)
        self.semester_var = tk.StringVar()
        semester_combo = ttk.Combobox(parent, textvariable=self.semester_var, 
                                     values=["Fall", "Spring", "Summer"], 
                                     width=22)
        semester_combo.grid(row=5, column=1, pady=2, padx=(5, 0))
        
        ttk.Label(parent, text="Year:").grid(row=6, column=0, sticky=tk.W, pady=2)
        self.year_var = tk.StringVar(value=str(datetime.now().year))
        ttk.Entry(parent, textvariable=self.year_var, width=25).grid(row=6, column=1, pady=2, padx=(5, 0))
        
        ttk.Label(parent, text="Status:").grid(row=7, column=0, sticky=tk.W, pady=2)
        self.status_var = tk.StringVar(value="active")
        status_combo = ttk.Combobox(parent, textvariable=self.status_var, 
                                   values=["active", "inactive", "completed"], 
                                   state="readonly", width=22)
        status_combo.grid(row=7, column=1, pady=2, padx=(5, 0))
        

        button_frame = ttk.Frame(parent)
        button_frame.grid(row=8, column=0, columnspan=3, pady=20)
        
        ttk.Button(button_frame, text="Add", command=self.add_course).grid(row=0, column=0, padx=2)
        ttk.Button(button_frame, text="Update", command=self.update_course).grid(row=0, column=1, padx=2)
        ttk.Button(button_frame, text="Delete", command=self.delete_course).grid(row=0, column=2, padx=2)
        ttk.Button(button_frame, text="Clear", command=self.clear_form).grid(row=0, column=3, padx=2)
        
 
        self.selected_course_code = None
    
    def load_courses(self):
  
  
        for item in self.courses_tree.get_children():
            self.courses_tree.delete(item)
        

        courses = self.course_manager.get_all_courses()
        for course in courses:
            self.courses_tree.insert('', 'end', values=(
                course['course_code'],
                course['course_name'],
                course['credits'],
                course['instructor'] or '',
                course['status']
            ))
    
    def on_search(self, event=None):
     
        search_term = self.search_var.get().strip()
        
    
        for item in self.courses_tree.get_children():
            self.courses_tree.delete(item)
        
     
        courses = self.course_manager.get_all_courses()
        
        if search_term:
            filtered_courses = []
            for course in courses:
                if (search_term.lower() in course['course_code'].lower() or
                    search_term.lower() in course['course_name'].lower() or
                    search_term.lower() in (course['instructor'] or '').lower()):
                    filtered_courses.append(course)
            courses = filtered_courses
        
        for course in courses:
            self.courses_tree.insert('', 'end', values=(
                course['course_code'],
                course['course_name'],
                course['credits'],
                course['instructor'] or '',
                course['status']
            ))
    
    def clear_search(self):
    
        self.search_var.set("")
        self.load_courses()
    
    def on_course_select(self, event):
      
        selection = self.courses_tree.selection()
        if selection:
            item = self.courses_tree.item(selection[0])
            values = item['values']
            
            # الحصول على بيانات المقرر الكاملة
            course = self.course_manager.get_course_by_code(values[0])  # Course Code

            if course:
                self.load_course_data(course)
    
    def load_course_data(self, course):
      
        self.selected_course_code = course['course_code']
        self.course_code_var.set(course['course_code'])
        self.course_name_var.set(course['course_name'])
        self.description_text.delete('1.0', tk.END)
        self.description_text.insert('1.0', course['description'] or '')
        self.credits_var.set(str(course['credits']))
        self.instructor_var.set(course['instructor'] or '')
        self.semester_var.set(course['semester'] or '')
        self.year_var.set(str(course['year']))
        self.status_var.set(course['status'])
    
    def clear_form(self):
      
        self.selected_course_code = None
        self.course_code_var.set("")
        self.course_name_var.set("")
        self.description_text.delete('1.0', tk.END)
        self.credits_var.set("3")
        self.instructor_var.set("")
        self.semester_var.set("")
        self.year_var.set(str(datetime.now().year))
        self.status_var.set("active")
    
    def validate_form(self):
       
        if not self.course_code_var.get().strip():
            messagebox.showerror("Error", "Course code is required")
            return False
        
        if not self.course_name_var.get().strip():
            messagebox.showerror("Error", "Course name is required")
            return False
        
        try:
            credits = int(self.credits_var.get())
            if credits <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Credits must be a positive integer")
            return False
        
        try:
            year = int(self.year_var.get())
            if year < 2000 or year > 2100:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Year must be a valid year")
            return False
        
        return True
    
    def add_course(self):
        
        if not self.validate_form():
            return
        
        course_data = {
            'course_code': self.course_code_var.get().strip(),
            'course_name': self.course_name_var.get().strip(),
            'description': self.description_text.get('1.0', tk.END).strip(),
            'credits': int(self.credits_var.get()),
            'instructor': self.instructor_var.get().strip(),
            'semester': self.semester_var.get().strip(),
            'year': int(self.year_var.get()),
            'status': self.status_var.get()
        }
        
        success, message = self.course_manager.add_course(course_data)
        if success:
            messagebox.showinfo("Success", message)
            self.clear_form()
            self.load_courses()
        else:
            messagebox.showerror("Error", message)
    
    def update_course(self):
      
        if not self.selected_course_code:
            messagebox.showerror("Error", "Please select a course to update")
            return
        
        if not self.validate_form():
            return
        
        course_data = {
            'course_name': self.course_name_var.get().strip(),
            'description': self.description_text.get('1.0', tk.END).strip(),
            'credits': int(self.credits_var.get()),
            'instructor': self.instructor_var.get().strip(),
            'semester': self.semester_var.get().strip(),
            'year': int(self.year_var.get()),
            'status': self.status_var.get()
        }
        
        success, message = self.course_manager.update_course(self.selected_course_code, course_data)
        if success:
            messagebox.showinfo("Success", message)
            self.load_courses()
        else:
            messagebox.showerror("Error", message)
    
    def delete_course(self):
       
        if not self.selected_course_code:
            messagebox.showerror("Error", "Please select a course to delete")
            return
        
        result = messagebox.askyesno("Confirm Delete", 
                                   f"Are you sure you want to delete course {self.selected_course_code}?")
        if result:
            success, message = self.course_manager.delete_course(self.selected_course_code)
            if success:
                messagebox.showinfo("Success", message)
                self.clear_form()
                self.load_courses()
            else:
                messagebox.showerror("Error", message)




class AddStudentDialog:
    def __init__(self, parent, student_manager):
        self.student_manager = student_manager
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Add New Student")
        self.dialog.geometry("400x500")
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
        main_frame.grid(row=0, column=0)
        ttk.Label(main_frame, text="Student ID:").grid(row=0, column=0, pady=5, sticky=tk.W)
        self.student_id_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.student_id_var).grid(row=0, column=1, pady=5)
        ttk.Label(main_frame, text="First Name:").grid(row=1, column=0, pady=5, sticky=tk.W)
        self.first_name_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.first_name_var).grid(row=1, column=1, pady=5)
        ttk.Label(main_frame, text="Last Name:").grid(row=2, column=0, pady=5, sticky=tk.W)
        self.last_name_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.last_name_var).grid(row=2, column=1, pady=5)
        ttk.Label(main_frame, text="Email:").grid(row=3, column=0, pady=5, sticky=tk.W)
        self.email_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.email_var).grid(row=3, column=1, pady=5)
        ttk.Label(main_frame, text="Phone:").grid(row=4, column=0, pady=5, sticky=tk.W)
        self.phone_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.phone_var).grid(row=4, column=1, pady=5)
        ttk.Label(main_frame, text="Date of Birth (YYYY-MM-DD):").grid(row=5, column=0, pady=5, sticky=tk.W)
        self.dob_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.dob_var).grid(row=5, column=1, pady=5)
        ttk.Label(main_frame, text="Address:").grid(row=6, column=0, pady=5, sticky=tk.W)
        self.address_text = tk.Text(main_frame, width=25, height=4)
        self.address_text.grid(row=6, column=1, pady=5)
        ttk.Button(main_frame, text="Add Student", command=self.add_student).grid(row=7, column=0, columnspan=2, pady=10)

    def add_student(self):
        student_data = {
            'student_id': self.student_id_var.get().strip(),
            'first_name': self.first_name_var.get().strip(),
            'last_name': self.last_name_var.get().strip(),
            'email': self.email_var.get().strip(),
            'phone': self.phone_var.get().strip(),
            'date_of_birth': self.dob_var.get().strip(),
            'address': self.address_text.get("1.0", tk.END).strip(),
            'status': 'active'
        }
        success, message = self.student_manager.add_student(student_data)
        if success:
            messagebox.showinfo("Success", message)
            self.dialog.destroy()
        else:
            messagebox.showerror("Error", message)

class AddCourseDialog:
    def __init__(self, parent, course_manager):
        self.course_manager = course_manager
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Add New Course")
        self.dialog.geometry("400x400")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        self.create_interface()

    def create_interface(self):
        frame = ttk.Frame(self.dialog, padding="20")
        frame.grid(row=0, column=0)
        self.code_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.desc_var = tk.StringVar()
        self.semester_var = tk.StringVar()
        self.year_var = tk.StringVar()
        ttk.Label(frame, text="Course Code").grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(frame, textvariable=self.code_var).grid(row=0, column=1)
        ttk.Label(frame, text="Course Name").grid(row=1, column=0, sticky=tk.W)
        ttk.Entry(frame, textvariable=self.name_var).grid(row=1, column=1)
        ttk.Label(frame, text="Description").grid(row=2, column=0, sticky=tk.W)
        ttk.Entry(frame, textvariable=self.desc_var).grid(row=2, column=1)
        ttk.Label(frame, text="Semester").grid(row=3, column=0, sticky=tk.W)
        ttk.Entry(frame, textvariable=self.semester_var).grid(row=3, column=1)
        ttk.Label(frame, text="Year").grid(row=4, column=0, sticky=tk.W)
        ttk.Entry(frame, textvariable=self.year_var).grid(row=4, column=1)
        ttk.Button(frame, text="Add Course", command=self.add_course).grid(row=5, column=0, columnspan=2, pady=10)

    def add_course(self):
        course_data = {
            'course_code': self.code_var.get(),
            'course_name': self.name_var.get(),
            'description': self.desc_var.get(),
            'semester': self.semester_var.get(),
            'year': self.year_var.get(),
            'status': 'active'
        }
        success, message = self.course_manager.add_course(course_data)
        if success:
            messagebox.showinfo("Success", message)
            self.dialog.destroy()
        else:
            messagebox.showerror("Error", message)

class EnrollStudentDialog:
    def __init__(self, parent, course_manager, student_manager):
        self.course_manager = course_manager
        self.student_manager = student_manager
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Enroll Student")
        self.dialog.geometry("400x200")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        self.create_interface()

    def create_interface(self):
        frame = ttk.Frame(self.dialog, padding="20")
        frame.grid(row=0, column=0)
        self.sid_var = tk.StringVar()
        self.code_var = tk.StringVar()
        ttk.Label(frame, text="Student ID").grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(frame, textvariable=self.sid_var).grid(row=0, column=1)
        ttk.Label(frame, text="Course Code").grid(row=1, column=0, sticky=tk.W)
        ttk.Entry(frame, textvariable=self.code_var).grid(row=1, column=1)
        ttk.Button(frame, text="Enroll", command=self.enroll).grid(row=2, column=0, columnspan=2, pady=10)

    def enroll(self):
        success, message = self.course_manager.enroll_student(
            self.sid_var.get(), self.code_var.get()
        )
        if success:
            messagebox.showinfo("Success", message)
            self.dialog.destroy()
        else:
            messagebox.showerror("Error", message)
