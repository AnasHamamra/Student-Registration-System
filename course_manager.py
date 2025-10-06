import sqlite3
from database_manager import DatabaseManager

class CourseManager:
    def __init__(self):
        self.db = DatabaseManager()
    
    def add_course(self, course_data):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO courses (course_code, course_name, description, 
                                   credits, instructor, semester, year, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                course_data['course_code'],
                course_data['course_name'],
                course_data.get('description', ''),
                course_data.get('credits', 3),
                course_data.get('instructor', ''),
                course_data.get('semester', ''),
                course_data.get('year', 2025),
                course_data.get('status', 'active')
            ))
            
            conn.commit()
            return True, "تم إضافة المقرر بنجاح"
            
        except sqlite3.IntegrityError:
            return False, "رمز المقرر موجود مسبقاً"
        except Exception as e:
            return False, f"خطأ في إضافة المقرر: {str(e)}"
        finally:
            conn.close()
    
    def get_all_courses(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, course_code, course_name, description, credits, 
                   instructor, semester, year, status
            FROM courses
            ORDER BY course_code
        ''')
        
        courses = cursor.fetchall()
        conn.close()
        
        return [
            {
                'id': course[0],
                'course_code': course[1],
                'course_name': course[2],
                'description': course[3],
                'credits': course[4],
                'instructor': course[5],
                'semester': course[6],
                'year': course[7],
                'status': course[8]
            }
            for course in courses
        ]
    
    def get_course_by_code(self, course_code):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, course_code, course_name, description, credits, 
                   instructor, semester, year, status
            FROM courses
            WHERE course_code = ?
        ''', (course_code,))
        
        course = cursor.fetchone()
        conn.close()
        
        if course:
            return {
                'id': course[0],
                'course_code': course[1],
                'course_name': course[2],
                'description': course[3],
                'credits': course[4],
                'instructor': course[5],
                'semester': course[6],
                'year': course[7],
                'status': course[8]
            }
        return None
    
    def update_course(self, course_code, course_data):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE courses 
                SET course_name = ?, description = ?, credits = ?, 
                    instructor = ?, semester = ?, year = ?, status = ?
                WHERE course_code = ?
            ''', (
                course_data['course_name'],
                course_data.get('description', ''),
                course_data.get('credits', 3),
                course_data.get('instructor', ''),
                course_data.get('semester', ''),
                course_data.get('year', 2025),
                course_data.get('status', 'active'),
                course_code
            ))
            
            if cursor.rowcount > 0:
                conn.commit()
                return True, "تم تحديث بيانات المقرر بنجاح"
            else:
                return False, "لم يتم العثور على المقرر"
                
        except Exception as e:
            return False, f"خطأ في تحديث بيانات المقرر: {str(e)}"
        finally:
            conn.close()
    
    def delete_course(self, course_code):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('DELETE FROM enrollments WHERE course_id = (SELECT id FROM courses WHERE course_code = ?)', (course_code,))
            cursor.execute('DELETE FROM courses WHERE course_code = ?', (course_code,))
            
            if cursor.rowcount > 0:
                conn.commit()
                return True, "تم حذف المقرر بنجاح"
            else:
                return False, "لم يتم العثور على المقرر"
                
        except Exception as e:
            return False, f"خطأ في حذف المقرر: {str(e)}"
        finally:
            conn.close()
    
    def enroll_student(self, student_id, course_code):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT id FROM students WHERE student_id = ?', (student_id,))
            student_db_id = cursor.fetchone()
            
            cursor.execute('SELECT id FROM courses WHERE course_code = ?', (course_code,))
            course_db_id = cursor.fetchone()
            
            if not student_db_id:
                return False, "لم يتم العثور على الطالب"
            
            if not course_db_id:
                return False, "لم يتم العثور على المقرر"
            
            cursor.execute('''
                INSERT INTO enrollments (student_id, course_id, enrollment_date, status)
                VALUES (?, ?, CURRENT_DATE, 'enrolled')
            ''', (student_db_id[0], course_db_id[0]))
            
            conn.commit()
            return True, "تم تسجيل الطالب في المقرر بنجاح"
            
        except sqlite3.IntegrityError:
            return False, "الطالب مسجل في هذا المقرر مسبقاً"
        except Exception as e:
            return False, f"خطأ في تسجيل الطالب: {str(e)}"
        finally:
            conn.close()
    
    def get_student_courses(self, student_id):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT c.course_code, c.course_name, c.credits, c.instructor, 
                   e.enrollment_date, e.grade, e.status
            FROM courses c
            JOIN enrollments e ON c.id = e.course_id
            JOIN students s ON s.id = e.student_id
            WHERE s.student_id = ?
            ORDER BY c.course_code
        ''', (student_id,))
        
        courses = cursor.fetchall()
        conn.close()
        
        return [
            {
                'course_code': course[0],
                'course_name': course[1],
                'credits': course[2],
                'instructor': course[3],
                'enrollment_date': course[4],
                'grade': course[5],
                'status': course[6]
            }
            for course in courses
        ]
    
    def get_course_students(self, course_code):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT s.student_id, s.first_name, s.last_name, s.email,
                   e.enrollment_date, e.grade, e.status
            FROM students s
            JOIN enrollments e ON s.id = e.student_id
            JOIN courses c ON c.id = e.course_id
            WHERE c.course_code = ?
            ORDER BY s.last_name, s.first_name
        ''', (course_code,))
        
        students = cursor.fetchall()
        conn.close()
        
        return [
            {
                'student_id': student[0],
                'first_name': student[1],
                'last_name': student[2],
                'email': student[3],
                'enrollment_date': student[4],
                'grade': student[5],
                'status': student[6]
            }
            for student in students
        ]
