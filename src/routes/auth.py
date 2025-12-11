from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from src.db import db
from src.models.admin import Admin
from src.models.teacher import Teacher
from src.models.student import Student

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

# ==================== ADMIN ROUTES ====================

@auth_bp.route('/admin/login', methods=['POST'])
def admin_login():
    data = request.get_json()
    
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({'message': 'Missing credentials'}), 400
    
    admin = Admin.query.filter_by(username=data['username']).first()
    
    if not admin or not admin.check_password(data['password']):
        return jsonify({'message': 'Invalid credentials'}), 401
    
    access_token = create_access_token(identity={'id': admin.id, 'role': 'admin'})
    return jsonify({'access_token': access_token, 'role': admin.role, 'username': admin.username}), 200

@auth_bp.route('/admin/register', methods=['POST'])
def admin_register():
    data = request.get_json()
    
    if not data or not data.get('username') or not data.get('password') or not data.get('email'):
        return jsonify({'message': 'Missing required fields'}), 400
    
    if Admin.query.filter_by(username=data['username']).first():
        return jsonify({'message': 'Admin already exists'}), 409
    
    if Admin.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email already exists'}), 409
    
    admin = Admin(username=data['username'], email=data['email'])
    admin.set_password(data['password'])
    
    db.session.add(admin)
    db.session.commit()
    
    return jsonify({'message': 'Admin registered successfully'}), 201

# ==================== TEACHER ROUTES ====================

@auth_bp.route('/teacher/login', methods=['POST'])
def teacher_login():
    data = request.get_json()
    
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'message': 'Missing credentials'}), 400
    
    teacher = Teacher.query.filter_by(email=data['email']).first()
    
    if not teacher or not teacher.check_password(data['password']):
        return jsonify({'message': 'Invalid credentials'}), 401
    
    access_token = create_access_token(identity={'id': teacher.id, 'role': 'teacher'})
    return jsonify({
        'access_token': access_token,
        'role': 'teacher',
        'teacher_id': teacher.id,
        'name': teacher.full_name
    }), 200

@auth_bp.route('/teacher/register', methods=['POST'])
def teacher_register():
    data = request.get_json()
    
    if not data or not data.get('first_name') or not data.get('last_name') or not data.get('email') or not data.get('password'):
        return jsonify({'message': 'Missing required fields'}), 400
    
    if Teacher.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email already exists'}), 409
    
    teacher = Teacher(
        first_name=data['first_name'],
        last_name=data['last_name'],
        email=data['email']
    )
    teacher.set_password(data['password'])
    
    db.session.add(teacher)
    db.session.commit()
    
    return jsonify({'message': 'Teacher registered successfully'}), 201

# ==================== STUDENT ROUTES ====================

@auth_bp.route('/student/login', methods=['POST'])
def student_login():
    data = request.get_json()
    
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'message': 'Missing credentials'}), 400
    
    student = Student.query.filter_by(email=data['email']).first()
    
    if not student or not student.check_password(data['password']):
        return jsonify({'message': 'Invalid credentials'}), 401
    
    access_token = create_access_token(identity={'id': student.id, 'role': 'student'})
    return jsonify({
        'access_token': access_token,
        'role': 'student',
        'student_id': student.id,
        'name': student.full_name
    }), 200

@auth_bp.route('/student/register', methods=['POST'])
def student_register():
    data = request.get_json()
    
    required_fields = ['first_name', 'last_name', 'email', 'password', 'teacher_id', 'date_of_birth']
    if not data or not all(field in data for field in required_fields):
        return jsonify({'message': 'Missing required fields'}), 400
    
    if Student.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email already exists'}), 409
    
    # Check if teacher exists
    teacher = Teacher.query.get(data['teacher_id'])
    if not teacher:
        return jsonify({'message': 'Teacher not found'}), 404
    
    student = Student(
        first_name=data['first_name'],
        last_name=data['last_name'],
        email=data['email'],
        date_of_birth=data['date_of_birth'],
        teacher_id=data['teacher_id']
    )
    student.set_password(data['password'])
    
    db.session.add(student)
    db.session.commit()
    
    return jsonify({'message': 'Student registered successfully'}), 201