from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from src.db import db
from src.models.teacher import Teacher
from src.models.student import Student

teacher_bp = Blueprint('teacher', __name__, url_prefix='/api/teacher')

@teacher_bp.route('/students', methods=['GET'])
@jwt_required()
def get_my_students():
    """Get all students taught by the current teacher"""
    identity = get_jwt_identity()
    
    # Verify the user is a teacher
    if identity.get('role') != 'teacher':
        return jsonify({'message': 'Only teachers can access this endpoint'}), 403
    
    teacher_id = identity.get('id')
    teacher = Teacher.query.get(teacher_id)
    
    if not teacher:
        return jsonify({'message': 'Teacher not found'}), 404
    
    students = Student.query.filter_by(teacher_id=teacher_id).all()
    
    students_data = [
        {
            'id': student.id,
            'name': student.full_name,
            'email': student.email,
            'date_of_birth': str(student.date_of_birth),
            'attendance': student.attendance,
            'enrolled_at': str(student.enrolled_at)
        }
        for student in students
    ]
    
    return jsonify({'students': students_data}), 200

@teacher_bp.route('/student/<int:student_id>', methods=['GET'])
@jwt_required()
def get_student_details(student_id):
    """Get details of a specific student"""
    identity = get_jwt_identity()
    
    if identity.get('role') != 'teacher':
        return jsonify({'message': 'Only teachers can access this endpoint'}), 403
    
    teacher_id = identity.get('id')
    student = Student.query.get(student_id)
    
    if not student:
        return jsonify({'message': 'Student not found'}), 404
    
    # Verify the student belongs to the teacher
    if student.teacher_id != teacher_id:
        return jsonify({'message': 'You can only view your own students'}), 403
    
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

@teacher_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """Get current teacher's profile"""
    identity = get_jwt_identity()
    
    if identity.get('role') != 'teacher':
        return jsonify({'message': 'Only teachers can access this endpoint'}), 403
    
    teacher_id = identity.get('id')
    teacher = Teacher.query.get(teacher_id)
    
    if not teacher:
        return jsonify({'message': 'Teacher not found'}), 404
    
    profile_data = {
        'id': teacher.id,
        'name': teacher.full_name,
        'email': teacher.email,
        'date_of_hire': str(teacher.date_of_hire),
        'total_students': len(teacher.students)
    }
    
    return jsonify(profile_data), 200
