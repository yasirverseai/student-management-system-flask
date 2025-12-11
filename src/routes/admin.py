from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from functools import wraps
from src.db import db
from src.models.student import Student
from src.models.teacher import Teacher
from src.models.admin import Admin

admin_bp = Blueprint('admin', __name__, url_prefix='/api/admin')

def admin_required(f):
    """Decorator to check if user is an admin"""
    @wraps(f)
    @jwt_required()
    def decorated_function(*args, **kwargs):
        identity = get_jwt_identity()
        if identity.get('role') != 'admin':
            return jsonify({'message': 'Only admins can access this endpoint'}), 403
        return f(*args, **kwargs)
    return decorated_function

# ==================== STUDENT MANAGEMENT ====================

@admin_bp.route('/students', methods=['GET'])
@admin_required
def get_all_students():
    """Get all students"""
    students = Student.query.all()
    students_data = [
        {
            'id': s.id,
            'name': s.full_name,
            'email': s.email,
            'teacher': s.teacher.full_name,
            'attendance': s.attendance
        }
        for s in students
    ]
    return jsonify({'students': students_data}), 200

@admin_bp.route('/student/<int:student_id>', methods=['GET'])
@admin_required
def get_student(student_id):
    """Get specific student details"""
    student = Student.query.get(student_id)
    
    if not student:
        return jsonify({'message': 'Student not found'}), 404
    
    student_data = {
        'id': student.id,
        'name': student.full_name,
        'email': student.email,
        'date_of_birth': str(student.date_of_birth),
        'attendance': student.attendance,
        'enrolled_at': str(student.enrolled_at),
        'teacher': {
            'id': student.teacher.id,
            'name': student.teacher.full_name
        }
    }
    
    return jsonify(student_data), 200

@admin_bp.route('/student/<int:student_id>/attendance', methods=['PUT'])
@admin_required
def update_attendance(student_id):
    """Update student attendance (Admin only)"""
    data = request.get_json()
    
    student = Student.query.get(student_id)
    
    if not student:
        return jsonify({'message': 'Student not found'}), 404
    
    if 'attendance' not in data:
        return jsonify({'message': 'Attendance value required'}), 400
    
    try:
        attendance_value = int(data.get('attendance'))
        if attendance_value < 0:
            return jsonify({'message': 'Attendance cannot be negative'}), 400
        
        student.attendance = attendance_value
        db.session.commit()
        
        return jsonify({
            'message': 'Attendance updated successfully',
            'student': student.full_name,
            'attendance': student.attendance
        }), 200
    except (ValueError, TypeError):
        return jsonify({'message': 'Invalid attendance value'}), 400

@admin_bp.route('/student/<int:student_id>', methods=['DELETE'])
@admin_required
def delete_student(student_id):
    """Delete a student"""
    student = Student.query.get(student_id)
    
    if not student:
        return jsonify({'message': 'Student not found'}), 404
    
    db.session.delete(student)
    db.session.commit()
    
    return jsonify({'message': 'Student deleted successfully'}), 200

# ==================== TEACHER MANAGEMENT ====================

@admin_bp.route('/teachers', methods=['GET'])
@admin_required
def get_all_teachers():
    """Get all teachers"""
    teachers = Teacher.query.all()
    teachers_data = [
        {
            'id': t.id,
            'name': t.full_name,
            'email': t.email,
            'total_students': len(t.students),
            'date_of_hire': str(t.date_of_hire)
        }
        for t in teachers
    ]
    return jsonify({'teachers': teachers_data}), 200

@admin_bp.route('/teacher/<int:teacher_id>', methods=['GET'])
@admin_required
def get_teacher(teacher_id):
    """Get specific teacher details"""
    teacher = Teacher.query.get(teacher_id)
    
    if not teacher:
        return jsonify({'message': 'Teacher not found'}), 404
    
    students_data = [
        {'id': s.id, 'name': s.full_name, 'email': s.email}
        for s in teacher.students
    ]
    
    teacher_data = {
        'id': teacher.id,
        'name': teacher.full_name,
        'email': teacher.email,
        'date_of_hire': str(teacher.date_of_hire),
        'students': students_data,
        'total_students': len(teacher.students)
    }
    
    return jsonify(teacher_data), 200

@admin_bp.route('/teacher/<int:teacher_id>', methods=['DELETE'])
@admin_required
def delete_teacher(teacher_id):
    """Delete a teacher"""
    teacher = Teacher.query.get(teacher_id)
    
    if not teacher:
        return jsonify({'message': 'Teacher not found'}), 404
    
    if teacher.students:
        return jsonify({'message': 'Cannot delete teacher with assigned students'}), 400
    
    db.session.delete(teacher)
    db.session.commit()
    
    return jsonify({'message': 'Teacher deleted successfully'}), 200

# ==================== ADMIN MANAGEMENT ====================

@admin_bp.route('/profile', methods=['GET'])
@admin_required
def get_admin_profile():
    """Get current admin's profile"""
    identity = get_jwt_identity()
    admin_id = identity.get('id')
    
    admin = Admin.query.get(admin_id)
    
    if not admin:
        return jsonify({'message': 'Admin not found'}), 404
    
    admin_data = {
        'id': admin.id,
        'username': admin.username,
        'email': admin.email,
        'role': admin.role
    }
    
    return jsonify(admin_data), 200

# ==================== STATISTICS ====================

@admin_bp.route('/statistics', methods=['GET'])
@admin_required
def get_statistics():
    """Get system statistics"""
    total_students = Student.query.count()
    total_teachers = Teacher.query.count()
    total_admins = Admin.query.count()
    
    stats = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_admins': total_admins,
        'average_attendance': 0
    }
    
    if total_students > 0:
        total_attendance = sum(s.attendance for s in Student.query.all())
        stats['average_attendance'] = round(total_attendance / total_students, 2)
    
    return jsonify(stats), 200