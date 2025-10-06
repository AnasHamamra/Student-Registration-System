import sqlite3
from datetime import datetime
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os
from database_manager import DatabaseManager

class ReportGenerator:
    def __init__(self):
        self.db = DatabaseManager()
        self.setup_fonts()
    
    def setup_fonts(self):
        try:
            font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
            if os.path.exists(font_path):
                pdfmetrics.registerFont(TTFont('Arabic', font_path))
        except:
            pass
    
    def get_students_report_data(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT s.student_id, s.first_name, s.last_name, s.email, s.phone, 
                   s.enrollment_date, s.status,
                   COUNT(e.id) as enrolled_courses
            FROM students s
            LEFT JOIN enrollments e ON s.id = e.student_id
            GROUP BY s.id
            ORDER BY s.last_name, s.first_name
        ''')
        students = cursor.fetchall()
        conn.close()
        return students
    
    def get_courses_report_data(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT c.course_code, c.course_name, c.credits, c.instructor, 
                   c.semester, c.year, c.status,
                   COUNT(e.id) as enrolled_students
            FROM courses c
            LEFT JOIN enrollments e ON c.id = e.course_id
            GROUP BY c.id
            ORDER BY c.course_code
        ''')
        courses = cursor.fetchall()
        conn.close()
        return courses
    
    def get_enrollments_report_data(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT s.student_id, s.first_name, s.last_name,
                   c.course_code, c.course_name, c.credits,
                   e.enrollment_date, e.grade, e.status
            FROM enrollments e
            JOIN students s ON s.id = e.student_id
            JOIN courses c ON c.id = e.course_id
            ORDER BY s.last_name, s.first_name, c.course_code
        ''')
        enrollments = cursor.fetchall()
        conn.close()
        return enrollments
    
    def generate_students_report_text(self, filename=None):
        if not filename:
            filename = f"reports/students_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        students = self.get_students_report_data()
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("تقرير الطلاب\n")
            f.write("=" * 50 + "\n")
            f.write(f"تاريخ التقرير: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"إجمالي عدد الطلاب: {len(students)}\n\n")
            f.write(f"{'رقم الطالب':<15} {'الاسم الأول':<15} {'الاسم الأخير':<15} {'البريد الإلكتروني':<25} {'المقررات المسجلة':<15} {'الحالة':<10}\n")
            f.write("-" * 110 + "\n")
            for student in students:
                f.write(f"{student[0]:<15} {student[1]:<15} {student[2]:<15} {student[3] or '':<25} {student[7]:<15} {student[6]:<10}\n")
        return filename
    
    def generate_courses_report_text(self, filename=None):
        if not filename:
            filename = f"reports/courses_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        courses = self.get_courses_report_data()
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("تقرير المقررات\n")
            f.write("=" * 50 + "\n")
            f.write(f"تاريخ التقرير: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"إجمالي عدد المقررات: {len(courses)}\n\n")
            f.write(f"{'رمز المقرر':<15} {'اسم المقرر':<30} {'الساعات':<10} {'المدرس':<20} {'الطلاب المسجلين':<15} {'الحالة':<10}\n")
            f.write("-" * 110 + "\n")
            for course in courses:
                f.write(f"{course[0]:<15} {course[1]:<30} {course[2]:<10} {course[3] or '':<20} {course[7]:<15} {course[6]:<10}\n")
        return filename
    
    def generate_students_report_pdf(self, filename=None):
        if not filename:
            filename = f"reports/students_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        students = self.get_students_report_data()
        doc = SimpleDocTemplate(filename, pagesize=A4)
        elements = []
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            spaceAfter=30,
            alignment=1
        )
        title = Paragraph("Students Report", title_style)
        elements.append(title)
        elements.append(Spacer(1, 12))
        info_style = ParagraphStyle(
            'Info',
            parent=styles['Normal'],
            fontSize=12,
            spaceAfter=20
        )
        info = Paragraph(f"Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br/>Total Students: {len(students)}", info_style)
        elements.append(info)
        data = [['Student ID', 'First Name', 'Last Name', 'Email', 'Enrolled Courses', 'Status']]
        for student in students:
            data.append([
                student[0],
                student[1],
                student[2],
                student[3] or '',
                str(student[7]),
                student[6]
            ])
        table = Table(data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(table)
        doc.build(elements)
        return filename
    
    def generate_courses_report_pdf(self, filename=None):
        if not filename:
            filename = f"reports/courses_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        courses = self.get_courses_report_data()
        doc = SimpleDocTemplate(filename, pagesize=A4)
        elements = []
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            spaceAfter=30,
            alignment=1
        )
        title = Paragraph("Courses Report", title_style)
        elements.append(title)
        elements.append(Spacer(1, 12))
        info_style = ParagraphStyle(
            'Info',
            parent=styles['Normal'],
            fontSize=12,
            spaceAfter=20
        )
        info = Paragraph(f"Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br/>Total Courses: {len(courses)}", info_style)
        elements.append(info)
        data = [['Course Code', 'Course Name', 'Credits', 'Instructor', 'Enrolled Students', 'Status']]
        for course in courses:
            data.append([
                course[0],
                course[1],
                str(course[2]),
                course[3] or '',
                str(course[7]),
                course[6]
            ])
        table = Table(data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(table)
        doc.build(elements)
        return filename
    
    def get_statistics(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM students WHERE status = 'active'")
        active_students = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM students")
        total_students = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM courses WHERE status = 'active'")
        active_courses = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM courses")
        total_courses = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM enrollments WHERE status = 'enrolled'")
        active_enrollments = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM enrollments")
        total_enrollments = cursor.fetchone()[0]
        conn.close()
        return {
            'active_students': active_students,
            'total_students': total_students,
            'active_courses': active_courses,
            'total_courses': total_courses,
            'active_enrollments': active_enrollments,
            'total_enrollments': total_enrollments
        }
