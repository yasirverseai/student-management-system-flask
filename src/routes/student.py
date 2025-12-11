from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from src.models.student import Student
from src.models.teacher import Teacher
from src.db import db

student_bp = Blueprint('student', __name__, url_prefix='/api/student')

@student_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """Get current student's profile"""
    identity = get_jwt_identity()
    
    # Verify the user is a student
    if identity.get('role') != 'student':
        return jsonify({'message': 'Only students can access this endpoint'}), 403
    
    student_id = identity.get('id')
    student = Student.query.get(student_id)
    
    if not student:
        return jsonify({'message': 'Student not found'}), 404
    
    profile_data = {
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
    
    return jsonify(profile_data), 200

@student_bp.route('/teacher', methods=['GET'])
@jwt_required()
def get_teacher():
    """Get current student's teacher information"""
    identity = get_jwt_identity()
    
    if identity.get('role') != 'student':
        return jsonify({'message': 'Only students can access this endpoint'}), 403
    
    student_id = identity.get('id')
    student = Student.query.get(student_id)
    
    if not student:
        return jsonify({'message': 'Student not found'}), 404
    
    teacher_data = {
        'id': student.teacher.id,
        'name': student.teacher.full_name,
        'email': student.teacher.email,
        'date_of_hire': str(student.teacher.date_of_hire)
    }
    
    return jsonify(teacher_data), 200

@student_bp.route('/attendance', methods=['GET'])
@jwt_required()
def get_attendance():
    """Get current student's attendance"""
    identity = get_jwt_identity()
    
    if identity.get('role') != 'student':
        return jsonify({'message': 'Only students can access this endpoint'}), 403
    
    student_id = identity.get('id')
    student = Student.query.get(student_id)
    
    if not student:
        return jsonify({'message': 'Student not found'}), 404
    
    return jsonify({'attendance': student.attendance}), 200