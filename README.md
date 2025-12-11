# Student Management System

A Flask-based Student Management System demonstrating the use of **Flask**, **SQLAlchemy**, **PyMySQL**, **Bcrypt**, and **Flask-JWT-Extended** libraries. The system implements role-based access control with three user types: Admin, Teacher, and Student.

## Features

✅ **Three User Roles:**
- **Admin:** Full system control, can manage students and teachers, update attendance
- **Teacher:** Can view and manage their assigned students
- **Student:** Can view their own profile, teacher information, and attendance

✅ **Security Features:**
- JWT (JSON Web Token) authentication using Flask-JWT-Extended
- Password hashing using Bcrypt
- Role-based access control (RBAC)
- Protected endpoints with authorization checks

✅ **Database:**
- SQLAlchemy ORM for database models
- PyMySQL for MySQL database connectivity
- Proper relationships between models

✅ **API Endpoints:**
- Authentication (login/register) for all three user types
- Admin endpoints for student and teacher management
- Teacher endpoints to view and manage students
- Student endpoints to view profile and attendance

## Project Structure

```
student_management_system/
├── app.py                          # Application entry point
├── requirements.txt                # Project dependencies
├── API_DOCUMENTATION.md            # Complete API documentation
├── test_api.py                     # API test script
├── README.md                       # This file
└── src/
    ├── __init__.py                 # Flask app factory
    ├── db.py                       # SQLAlchemy database instance
    ├── extentions.py               # Flask extensions (Bcrypt, JWT)
    ├── models/
    │   ├── __init__.py
    │   ├── admin.py                # Admin model
    │   ├── teacher.py              # Teacher model
    │   └── student.py              # Student model
    └── routes/
        ├── __init__.py
        ├── auth.py                 # Authentication routes
        ├── admin.py                # Admin-only routes
        ├── teacher.py              # Teacher routes
        └── student.py              # Student routes
```

## Installation & Setup

### Prerequisites
- Python 3.7+
- MySQL Server
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Setup MySQL Database

```sql
CREATE DATABASE student_management_system;
```

Update the database URI in `src/__init__.py` if needed:
```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://username:password@localhost/student_management_system'
```

### Step 3: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## API Usage

### Base URL
```
http://localhost:5000/api
```

### Authentication

All protected endpoints require a JWT token in the Authorization header:

```
Authorization: Bearer <your_jwt_token>
```

### Quick Start Example

#### 1. Register Admin
```bash
curl -X POST http://localhost:5000/api/auth/admin/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin1",
    "email": "admin@example.com",
    "password": "admin123"
  }'
```

#### 2. Login as Admin
```bash
curl -X POST http://localhost:5000/api/auth/admin/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin1",
    "password": "admin123"
  }'
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "role": "admin",
  "username": "admin1"
}
```

#### 3. Use Token to Access Protected Endpoints
```bash
curl -X GET http://localhost:5000/api/admin/students \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

## Available Endpoints

### Authentication Routes (`/api/auth`)
- `POST /admin/register` - Register new admin
- `POST /admin/login` - Login admin
- `POST /teacher/register` - Register new teacher
- `POST /teacher/login` - Login teacher
- `POST /student/register` - Register new student
- `POST /student/login` - Login student

### Admin Routes (`/api/admin`) - Requires Admin Token
- `GET /students` - Get all students
- `GET /student/<id>` - Get specific student
- `PUT /student/<id>/attendance` - Update student attendance ⭐
- `DELETE /student/<id>` - Delete student
- `GET /teachers` - Get all teachers
- `GET /teacher/<id>` - Get specific teacher
- `DELETE /teacher/<id>` - Delete teacher
- `GET /profile` - Get admin profile
- `GET /statistics` - Get system statistics

### Teacher Routes (`/api/teacher`) - Requires Teacher Token
- `GET /students` - Get all assigned students
- `GET /student/<id>` - Get specific student details
- `GET /profile` - Get teacher profile

### Student Routes (`/api/student`) - Requires Student Token
- `GET /profile` - Get own profile
- `GET /teacher` - Get teacher information
- `GET /attendance` - Get own attendance

## Testing

Run the automated test script:

```bash
python test_api.py
```

This script will:
1. Register and login users of all three roles
2. Test all endpoints
3. Verify role-based access control
4. Display results with detailed output

## Libraries Used & Their Purpose

### Flask
- Web framework for building the API
- Handles HTTP requests and routing

### Flask-SQLAlchemy
- ORM (Object-Relational Mapping) for database operations
- Simplifies model definitions and database queries

### PyMySQL
- Python driver for MySQL
- Enables connectivity to MySQL database
- Used by SQLAlchemy to communicate with MySQL

### Bcrypt (Flask-Bcrypt)
- Password hashing library
- Ensures passwords are securely stored
- `set_password()` - Hash password before storing
- `check_password()` - Verify password during login

### Flask-JWT-Extended
- JWT authentication library
- Issues tokens on login
- Protects endpoints with `@jwt_required()` decorator
- Enables role-based access control

## Key Implementation Details

### Password Security
```python
# Hash password on registration
admin.set_password('password123')

# Verify password on login
if admin.check_password(password_input):
    # Create JWT token
    access_token = create_access_token(identity={...})
```

### JWT Tokens
```python
# Token includes user ID and role
access_token = create_access_token(identity={'id': user.id, 'role': 'admin'})

# Protected endpoints extract identity
@jwt_required()
def protected_route():
    identity = get_jwt_identity()
    user_id = identity.get('id')
    user_role = identity.get('role')
```

### Role-Based Access Control
```python
# Custom decorator for admin-only endpoints
def admin_required(f):
    @jwt_required()
    def decorated_function(*args, **kwargs):
        identity = get_jwt_identity()
        if identity.get('role') != 'admin':
            return jsonify({'message': 'Only admins can access this endpoint'}), 403
        return f(*args, **kwargs)
    return decorated_function

# Usage
@admin_bp.route('/students', methods=['GET'])
@admin_required
def get_all_students():
    ...
```

### Attendance Management (Admin Only)
```python
@admin_bp.route('/student/<int:student_id>/attendance', methods=['PUT'])
@admin_required
def update_attendance(student_id):
    """Only admins can update student attendance"""
    data = request.get_json()
    student = Student.query.get(student_id)
    student.attendance = data.get('attendance')
    db.session.commit()
    return jsonify({'message': 'Attendance updated successfully'}), 200
```

## Database Models

### Admin Model
```python
- id (Primary Key)
- username (Unique)
- email (Unique)
- password_hash
- role (default: 'admin')
```

### Teacher Model
```python
- id (Primary Key)
- first_name
- last_name
- email (Unique)
- password_hash
- date_of_hire
- students (Relationship: One-to-Many)
```

### Student Model
```python
- id (Primary Key)
- first_name
- last_name
- email (Unique)
- password_hash
- date_of_birth
- attendance (default: 0)
- enrolled_at
- teacher_id (Foreign Key)
- teacher (Relationship: Many-to-One)
```

## Error Handling

The application returns appropriate HTTP status codes:

- `200 OK` - Successful GET/PUT request
- `201 Created` - Successful POST request (registration)
- `400 Bad Request` - Missing or invalid data
- `401 Unauthorized` - Invalid credentials
- `403 Forbidden` - User lacks required role/permission
- `404 Not Found` - Resource not found
- `409 Conflict` - Resource already exists (duplicate email/username)

## Security Considerations

1. **Change JWT Secret Key:** Update `JWT_SECRET_KEY` in production
2. **Use Environment Variables:** Store sensitive config in `.env`
3. **HTTPS:** Use HTTPS in production
4. **Input Validation:** All endpoints validate input data
5. **Password Hashing:** All passwords are bcrypt hashed
6. **Role-Based Access:** Each endpoint checks user role

## Assignment Learning Outcomes

This project demonstrates proficiency in:

✅ **Flask Framework** - REST API development
✅ **SQLAlchemy ORM** - Database modeling and relationships
✅ **PyMySQL** - Database connectivity
✅ **Bcrypt** - Secure password hashing
✅ **JWT Authentication** - Token-based security
✅ **Authorization** - Role-based access control
✅ **REST Principles** - Proper HTTP methods and status codes
✅ **Error Handling** - Comprehensive error responses

## License

This is an educational project for learning purposes.

## Support

For detailed API documentation, see [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
