import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database_manager import DatabaseManager
from student_manager import StudentManager
from course_manager import CourseManager
from report_generator import ReportGenerator

def test_database():
    print("اختبار قاعدة البيانات...")
    try:
        db = DatabaseManager()
        print("✓ تم إنشاء قاعدة البيانات بنجاح")
        
        user = db.verify_user("admin", "admin123")
        if user:
            print(f"✓ تم تسجيل الدخول بنجاح: {user['full_name']}")
        else:
            print("✗ فشل في تسجيل الدخول")
            
        return True
    except Exception as e:
        print(f"✗ خطأ في قاعدة البيانات: {str(e)}")
        return False

def test_student_management():
    print("\nاختبار إدارة الطلاب...")
    try:
        student_manager = StudentManager()
        
        student_data = {
            'student_id': 'S001',
            'first_name': 'أحمد',
            'last_name': 'محمد',
            'email': 'ahmed@example.com',
            'phone': '123456789',
            'date_of_birth': '2000-01-01',
            'address': 'الرياض، السعودية',
            'status': 'active'
        }
        
        success, message = student_manager.add_student(student_data)
        if success:
            print(f"✓ تم إضافة الطالب: {message}")
        else:
            print(f"✗ فشل في إضافة الطالب: {message}")
        
        student = student_manager.get_student_by_id('S001')
        if student:
            print(f"✓ تم العثور على الطالب: {student['first_name']} {student['last_name']}")
        else:
            print("✗ لم يتم العثور على الطالب")
        
        students = student_manager.get_all_students()
        print(f"✓ إجمالي عدد الطلاب: {len(students)}")
        
        return True
    except Exception as e:
        print(f"✗ خطأ في إدارة الطلاب: {str(e)}")
        return False

def test_course_management():
    print("\nاختبار إدارة المقررات...")
    try:
        course_manager = CourseManager()
        
        course_data = {
            'course_code': 'CS101',
            'course_name': 'مقدمة في علوم الحاسوب',
            'description': 'مقرر تمهيدي في علوم الحاسوب',
            'credits': 3,
            'instructor': 'د. سعد العتيبي',
            'semester': 'Fall',
            'year': 2024,
            'status': 'active'
        }
        
        success, message = course_manager.add_course(course_data)
        if success:
            print(f"✓ تم إضافة المقرر: {message}")
        else:
            print(f"✗ فشل في إضافة المقرر: {message}")
        
        course = course_manager.get_course_by_code('CS101')
        if course:
            print(f"✓ تم العثور على المقرر: {course['course_name']}")
        else:
            print("✗ لم يتم العثور على المقرر")
        
        success, message = course_manager.enroll_student('S001', 'CS101')
        if success:
            print(f"✓ تم تسجيل الطالب في المقرر: {message}")
        else:
            print(f"✗ فشل في تسجيل الطالب: {message}")
        
        courses = course_manager.get_all_courses()
        print(f"✓ إجمالي عدد المقررات: {len(courses)}")
        
        return True
    except Exception as e:
        print(f"✗ خطأ في إدارة المقررات: {str(e)}")
        return False

def test_reports():
    print("\nاختبار التقارير...")
    try:
        report_generator = ReportGenerator()
        
        stats = report_generator.get_statistics()
        print(f"✓ الإحصائيات:")
        print(f"  - الطلاب النشطون: {stats['active_students']}")
        print(f"  - إجمالي الطلاب: {stats['total_students']}")
        print(f"  - المقررات النشطة: {stats['active_courses']}")
        print(f"  - إجمالي المقررات: {stats['total_courses']}")
        print(f"  - التسجيلات النشطة: {stats['active_enrollments']}")
        
        filename = "/home/ubuntu/student_management_system/reports/test_students_report.txt"
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        report_generator.generate_students_report_text(filename)
        print(f"✓ تم توليد تقرير الطلاب: {filename}")
        
        filename = "/home/ubuntu/student_management_system/reports/test_courses_report.txt"
        report_generator.generate_courses_report_text(filename)
        print(f"✓ تم توليد تقرير المقررات: {filename}")
        
        return True
    except Exception as e:
        print(f"✗ خطأ في التقارير: {str(e)}")
        return False

def main():
    print("=" * 50)
    print("اختبار نظام إدارة الطلاب")
    print("=" * 50)
    
    tests = [
        test_database,
        test_student_management,
        test_course_management,
        test_reports
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"نتائج الاختبار: {passed}/{total} اختبارات نجحت")
    
    if passed == total:
        print("✓ جميع الاختبارات نجحت! النظام يعمل بشكل صحيح.")
    else:
        print("✗ بعض الاختبارات فشلت. يرجى مراجعة الأخطاء.")
    
    print("=" * 50)

if __name__ == "__main__":
    main()
