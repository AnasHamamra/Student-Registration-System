import sqlite3
from datetime import datetime
from database_manager import DatabaseManager

class StudentManager:
    def __init__(self):
        self.db = DatabaseManager()
    
    def add_student(self, student_data):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO students (student_id, first_name, last_name, email, 
                                    phone, date_of_birth, address, enrollment_date, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                student_data['student_id'],
                student_data['first_name'],
                student_data['last_name'],
                student_data.get('email', ''),
                student_data.get('phone', ''),
                student_data.get('date_of_birth', ''),
                student_data.get('address', ''),
                student_data.get('enrollment_date', datetime.now().strftime('%Y-%m-%d')),
                student_data.get('status', 'active')
            ))
            
            conn.commit()
            return True, "تم إضافة الطالب بنجاح"
            
        except sqlite3.IntegrityError:
            return False, "رقم الطالب موجود مسبقاً"
        except Exception as e:
            return False, f"خطأ في إضافة الطالب: {str(e)}"
        finally:
            conn.close()
    
    def get_all_students(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, student_id, first_name, last_name, email, phone, 
                   date_of_birth, address, enrollment_date, status
            FROM students
            ORDER BY last_name, first_name
        ''')
        
        students = cursor.fetchall()
        conn.close()
        
        return [
            {
                'id': student[0],
                'student_id': student[1],
                'first_name': student[2],
                'last_name': student[3],
                'email': student[4],
                'phone': student[5],
                'date_of_birth': student[6],
                'address': student[7],
                'enrollment_date': student[8],
                'status': student[9]
            }
            for student in students
        ]
    
    def get_student_by_id(self, student_id):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, student_id, first_name, last_name, email, phone, 
                   date_of_birth, address, enrollment_date, status
            FROM students
            WHERE student_id = ?
        ''', (student_id,))
        
        student = cursor.fetchone()
        conn.close()
        
        if student:
            return {
                'id': student[0],
                'student_id': student[1],
                'first_name': student[2],
                'last_name': student[3],
                'email': student[4],
                'phone': student[5],
                'date_of_birth': student[6],
                'address': student[7],
                'enrollment_date': student[8],
                'status': student[9]
            }
        return None
    
    def update_student(self, student_id, student_data):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE students 
                SET first_name = ?, last_name = ?, email = ?, phone = ?, 
                    date_of_birth = ?, address = ?, status = ?
                WHERE student_id = ?
            ''', (
                student_data['first_name'],
                student_data['last_name'],
                student_data.get('email', ''),
                student_data.get('phone', ''),
                student_data.get('date_of_birth', ''),
                student_data.get('address', ''),
                student_data.get('status', 'active'),
                student_id
            ))
            
            if cursor.rowcount > 0:
                conn.commit()
                return True, "تم تحديث بيانات الطالب بنجاح"
            else:
                return False, "لم يتم العثور على الطالب"
                
        except Exception as e:
            return False, f"خطأ في تحديث بيانات الطالب: {str(e)}"
        finally:
            conn.close()
    
    def delete_student(self, student_id):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('DELETE FROM enrollments WHERE student_id = (SELECT id FROM students WHERE student_id = ?)', (student_id,))
            cursor.execute('DELETE FROM students WHERE student_id = ?', (student_id,))
            
            if cursor.rowcount > 0:
                conn.commit()
                return True, "تم حذف الطالب بنجاح"
            else:
                return False, "لم يتم العثور على الطالب"
                
        except Exception as e:
            return False, f"خطأ في حذف الطالب: {str(e)}"
        finally:
            conn.close()
    
    def search_students(self, search_term):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, student_id, first_name, last_name, email, phone, 
                   date_of_birth, address, enrollment_date, status
            FROM students
            WHERE student_id LIKE ? OR first_name LIKE ? OR last_name LIKE ? OR email LIKE ?
            ORDER BY last_name, first_name
        ''', (f'%{search_term}%', f'%{search_term}%', f'%{search_term}%', f'%{search_term}%'))
        
        students = cursor.fetchall()
        conn.close()
        
        return [
            {
                'id': student[0],
                'student_id': student[1],
                'first_name': student[2],
                'last_name': student[3],
                'email': student[4],
                'phone': student[5],
                'date_of_birth': student[6],
                'address': student[7],
                'enrollment_date': student[8],
                'status': student[9]
            }
            for student in students
        ]
