# STUDENT MANAGEMENT SYSTEM - COMPLETE IMPLEMENTATION

## 📋 Project Overview

A comprehensive Flask-based Student Management System demonstrating the integration of:
- **Flask** - Web framework
- **SQLAlchemy** - ORM and database models
- **PyMySQL** - MySQL database connectivity
- **Bcrypt** - Secure password hashing
- **Flask-JWT-Extended** - Token-based authentication

## ✅ ASSIGNMENT REQUIREMENTS MET

### ✅ Three User Types
1. **Admin** - System administrator with full control
2. **Teacher** - Can manage students assigned to them
3. **Student** - Can view own profile and attendance

### ✅ Admin Login
- `POST /api/auth/admin/login` - Secure login with JWT
- `POST /api/auth/admin/register` - Register new admins

### ✅ Admin-Only Attendance Modification
- `PUT /api/admin/student/<id>/attendance` - Only admins can modify
- Protected with role-based access control
- Returns 403 Forbidden for non-admin users

### ✅ Library Implementation
- **Flask-JWT-Extended**: Token generation and verification
- **Bcrypt**: Password hashing and verification
- **SQLAlchemy**: Database models and relationships
- **PyMySQL**: MySQL database driver

### ✅ Current Folder Structure
All files organized in the provided structure with proper separation of concerns.

## 📁 Project Structure

```
student_management_system/
├── app.py                          # Flask entry point
├── requirements.txt                # Python dependencies
├── test_api.py                     # Automated API tests
│
├── DOCUMENTATION FILES:
├── README.md                       # Project setup & overview
├── API_DOCUMENTATION.md            # Complete API reference
├── QUICK_REFERENCE.md              # Quick command reference
├── IMPLEMENTATION_SUMMARY.md       # Implementation details
├── ARCHITECTURE.md                 # System architecture & diagrams
│
└── src/
    ├── __init__.py                 # Flask app factory
    ├── db.py                       # SQLAlchemy database
    ├── extentions.py               # Bcrypt & JWT extensions
    │
    ├── models/
    │   ├── admin.py                # Admin user model
    │   ├── teacher.py              # Teacher user model
    │   └── student.py              # Student user model
    │
    └── routes/
        ├── auth.py                 # Authentication endpoints
        ├── admin.py                # Admin management endpoints
        ├── teacher.py              # Teacher endpoints
        └── student.py              # Student endpoints
```

## 🔐 Authentication & Authorization

### JWT Token Structure
```json
{
  "identity": {
    "id": 1,
    "role": "admin"
  },
  "exp": 1702123456
}
```

### Role-Based Access Control
| Endpoint | Admin | Teacher | Student |
|----------|-------|---------|---------|
| `/admin/students` | ✅ | ❌ 403 | ❌ 403 |
| `/admin/student/<id>/attendance` | ✅ | ❌ 403 | ❌ 403 |
| `/teacher/students` | ❌ 403 | ✅ | ❌ 403 |
| `/student/profile` | ❌ 403 | ❌ 403 | ✅ |

## 📊 Database Models

### Admin Model
```python
- id (Primary Key)
- username (Unique)
- email (Unique)
- password_hash (Bcrypt)
- role (default: 'admin')
```

### Teacher Model
```python
- id (Primary Key)
- first_name
- last_name
- email (Unique)
- password_hash (Bcrypt)
- date_of_hire
- students → Relationship (One-to-Many)
```

### Student Model
```python
- id (Primary Key)
- first_name
- last_name
- email (Unique)
- password_hash (Bcrypt)
- date_of_birth
- attendance (default: 0)
- enrolled_at
- teacher_id (Foreign Key)
- teacher → Relationship (Many-to-One)
```

## 🔌 Core API Endpoints

### Authentication (`/api/auth`)
- `POST /admin/register` - Register admin
- `POST /admin/login` - Admin login (JWT)
- `POST /teacher/register` - Register teacher
- `POST /teacher/login` - Teacher login (JWT)
- `POST /student/register` - Register student
- `POST /student/login` - Student login (JWT)

### Admin Routes (`/api/admin`) - JWT + Admin Role Required
- `GET /students` - List all students
- `GET /student/<id>` - Get student details
- `PUT /student/<id>/attendance` - **Update attendance (ADMIN ONLY)**
- `DELETE /student/<id>` - Delete student
- `GET /teachers` - List all teachers
- `GET /teacher/<id>` - Get teacher details
- `DELETE /teacher/<id>` - Delete teacher
- `GET /profile` - Get admin profile
- `GET /statistics` - Get system statistics

### Teacher Routes (`/api/teacher`) - JWT + Teacher Role Required
- `GET /students` - Get assigned students
- `GET /student/<id>` - Get student details
- `GET /profile` - Get teacher profile

### Student Routes (`/api/student`) - JWT + Student Role Required
- `GET /profile` - Get own profile
- `GET /teacher` - Get assigned teacher
- `GET /attendance` - Get own attendance

## 🔒 Security Features

### 1. Password Security
```python
# Bcrypt hashing (one-way, salted)
admin.set_password("password123")
# Stores: $2b$12$xXxXxXx...ZzZzZz (60 characters)

# Verification
admin.check_password("password123")  # Returns True/False
```

### 2. JWT Authentication
```python
# Token generation on login
access_token = create_access_token(
    identity={'id': user.id, 'role': user.role}
)

# Token verification on protected endpoints
@jwt_required()
def protected_route():
    identity = get_jwt_identity()
    # Extract user info from token
```

### 3. Role-Based Access Control
```python
# Custom decorator for admin-only endpoints
@admin_required
def admin_endpoint():
    # Only executes if user is admin
    # Returns 403 Forbidden otherwise
```

### 4. Input Validation
- Required field checks
- Email uniqueness validation
- Data type validation
- Relationship verification

## 🧪 Testing

### Automated Tests
Run `python test_api.py` to test:
- Admin registration and login
- Teacher registration and login
- Student registration and login
- All admin endpoints
- All teacher endpoints
- All student endpoints
- Role-based access control

### Manual Testing
Use cURL or Postman with examples from `QUICK_REFERENCE.md`

## 📚 Documentation Files

1. **README.md** - Project setup, installation, and overview
2. **API_DOCUMENTATION.md** - Complete API reference with examples
3. **QUICK_REFERENCE.md** - Quick commands and cURL examples
4. **IMPLEMENTATION_SUMMARY.md** - Implementation details
5. **ARCHITECTURE.md** - System architecture with diagrams

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create MySQL database
# In MySQL: CREATE DATABASE student_management_system;

# 3. Run the application
python app.py

# 4. Run tests (in another terminal)
python test_api.py
```

## 📝 Example Workflow

### 1. Admin Registration
```bash
POST /api/auth/admin/register
{
  "username": "admin1",
  "email": "admin@example.com",
  "password": "admin123"
}
```

### 2. Admin Login
```bash
POST /api/auth/admin/login
{
  "username": "admin1",
  "password": "admin123"
}
# Response: {"access_token": "JWT_TOKEN", "role": "admin"}
```

### 3. Register Teacher
```bash
POST /api/auth/teacher/register
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "teacher@example.com",
  "password": "teacher123"
}
```

### 4. Register Student
```bash
POST /api/auth/student/register
{
  "first_name": "Jane",
  "last_name": "Doe",
  "email": "student@example.com",
  "password": "student123",
  "teacher_id": 1,
  "date_of_birth": "2005-01-15"
}
```

### 5. Admin Updates Attendance
```bash
PUT /api/admin/student/1/attendance
Authorization: Bearer JWT_ADMIN_TOKEN
{
  "attendance": 20
}
```

### 6. Student Views Own Attendance
```bash
GET /api/student/attendance
Authorization: Bearer JWT_STUDENT_TOKEN
# Response: {"attendance": 20}
```

### 7. Teacher Views Students
```bash
GET /api/teacher/students
Authorization: Bearer JWT_TEACHER_TOKEN
# Returns list of students assigned to teacher
```

## 💡 Key Learning Points

### Flask-JWT-Extended
- `create_access_token()` - Generate JWT tokens
- `@jwt_required()` - Protect endpoints
- `get_jwt_identity()` - Extract user info from token
- Custom claims in tokens (role, permissions)

### Bcrypt
- `generate_password_hash()` - Hash passwords
- `check_password_hash()` - Verify passwords
- Automatic salt generation
- One-way encryption

### SQLAlchemy
- Model definitions with `db.Model`
- Relationships (One-to-Many, Many-to-One)
- Foreign keys for data integrity
- Query operations (filter_by, get, all)

### PyMySQL
- MySQL driver for Python
- Used by SQLAlchemy for database connectivity
- Supports transactions and commits

### REST API Design
- Proper HTTP methods (GET, POST, PUT, DELETE)
- Correct status codes (200, 201, 400, 401, 403, 404, 409)
- JSON request/response format
- RESTful endpoint naming

## ✨ Features Demonstrated

✅ User authentication with JWT
✅ Password hashing with Bcrypt
✅ Role-based access control
✅ SQLAlchemy ORM relationships
✅ MySQL database connectivity
✅ Input validation
✅ Error handling
✅ Protected endpoints
✅ Role-specific functionality
✅ Attendance management by admins only
✅ Complete API documentation
✅ Automated testing

## 🎯 Assignment Completion Status

| Requirement | Status | Location |
|-------------|--------|----------|
| Three user types | ✅ Complete | Admin, Teacher, Student models |
| Admin login | ✅ Complete | `/api/auth/admin/login` |
| Admin-only attendance | ✅ Complete | `/api/admin/student/<id>/attendance` |
| Flask usage | ✅ Complete | app.py, routes/ |
| SQLAlchemy usage | ✅ Complete | models/ |
| PyMySQL usage | ✅ Complete | requirements.txt |
| Bcrypt usage | ✅ Complete | models/ |
| Flask-JWT-Extended | ✅ Complete | routes/ |
| Folder structure | ✅ Complete | Current structure |
| Working endpoints | ✅ Complete | All routes implemented |

## 📞 Support

For detailed information:
- API endpoints: See `API_DOCUMENTATION.md`
- Quick commands: See `QUICK_REFERENCE.md`
- Architecture: See `ARCHITECTURE.md`
- Setup: See `README.md`
- Implementation: See `IMPLEMENTATION_SUMMARY.md`

---

**Status**: ✅ Complete and Ready for Demonstration
**Last Updated**: December 11, 2025
