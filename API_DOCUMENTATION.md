# Student Management System API Documentation

## Overview
This is a Flask-based Student Management System with role-based access control using JWT authentication. Three user roles exist: Admin, Teacher, and Student.

## Base URL
```
http://localhost:5000/api
```

---

## Authentication Routes (`/api/auth`)

### 1. Admin Login
- **Endpoint:** `POST /auth/admin/login`
- **Description:** Authenticate admin user
- **Request Body:**
```json
{
  "username": "admin_username",
  "password": "admin_password"
}
```
- **Response (200):**
```json
{
  "access_token": "jwt_token_here",
  "role": "admin",
  "username": "admin_username"
}
```

### 2. Admin Register
- **Endpoint:** `POST /auth/admin/register`
- **Description:** Register a new admin
- **Request Body:**
```json
{
  "username": "new_admin",
  "email": "admin@example.com",
  "password": "secure_password"
}
```
- **Response (201):** `{"message": "Admin registered successfully"}`

### 3. Teacher Login
- **Endpoint:** `POST /auth/teacher/login`
- **Description:** Authenticate teacher user
- **Request Body:**
```json
{
  "email": "teacher@example.com",
  "password": "teacher_password"
}
```
- **Response (200):**
```json
{
  "access_token": "jwt_token_here",
  "role": "teacher",
  "teacher_id": 1,
  "name": "John Doe"
}
```

### 4. Teacher Register
- **Endpoint:** `POST /auth/teacher/register`
- **Description:** Register a new teacher
- **Request Body:**
```json
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "teacher@example.com",
  "password": "secure_password"
}
```
- **Response (201):** `{"message": "Teacher registered successfully"}`

### 5. Student Login
- **Endpoint:** `POST /auth/student/login`
- **Description:** Authenticate student user
- **Request Body:**
```json
{
  "email": "student@example.com",
  "password": "student_password"
}
```
- **Response (200):**
```json
{
  "access_token": "jwt_token_here",
  "role": "student",
  "student_id": 1,
  "name": "Jane Doe"
}
```

### 6. Student Register
- **Endpoint:** `POST /auth/student/register`
- **Description:** Register a new student
- **Request Body:**
```json
{
  "first_name": "Jane",
  "last_name": "Doe",
  "email": "student@example.com",
  "password": "secure_password",
  "teacher_id": 1,
  "date_of_birth": "2005-01-15"
}
```
- **Response (201):** `{"message": "Student registered successfully"}`

---

## Admin Routes (`/api/admin`)
**All admin routes require JWT token with admin role**

Header:
```
Authorization: Bearer <jwt_token>
```

### Student Management

#### Get All Students
- **Endpoint:** `GET /admin/students`
- **Response (200):**
```json
{
  "students": [
    {
      "id": 1,
      "name": "Jane Doe",
      "email": "student@example.com",
      "teacher": "John Doe",
      "attendance": 15
    }
  ]
}
```

#### Get Student Details
- **Endpoint:** `GET /admin/student/<student_id>`
- **Response (200):**
```json
{
  "id": 1,
  "name": "Jane Doe",
  "email": "student@example.com",
  "date_of_birth": "2005-01-15",
  "attendance": 15,
  "enrolled_at": "2024-12-11 10:30:00",
  "teacher": {
    "id": 1,
    "name": "John Doe"
  }
}
```

#### Update Student Attendance
- **Endpoint:** `PUT /admin/student/<student_id>/attendance`
- **Description:** Update student attendance count
- **Request Body:**
```json
{
  "attendance": 20
}
```
- **Response (200):**
```json
{
  "message": "Attendance updated successfully",
  "student": "Jane Doe",
  "attendance": 20
}
```

#### Delete Student
- **Endpoint:** `DELETE /admin/student/<student_id>`
- **Response (200):** `{"message": "Student deleted successfully"}`

### Teacher Management

#### Get All Teachers
- **Endpoint:** `GET /admin/teachers`
- **Response (200):**
```json
{
  "teachers": [
    {
      "id": 1,
      "name": "John Doe",
      "email": "teacher@example.com",
      "total_students": 5,
      "date_of_hire": "2023-09-01 09:00:00"
    }
  ]
}
```

#### Get Teacher Details
- **Endpoint:** `GET /admin/teacher/<teacher_id>`
- **Response (200):**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "teacher@example.com",
  "date_of_hire": "2023-09-01 09:00:00",
  "students": [
    {
      "id": 1,
      "name": "Jane Doe",
      "email": "student@example.com"
    }
  ],
  "total_students": 1
}
```

#### Delete Teacher
- **Endpoint:** `DELETE /admin/teacher/<teacher_id>`
- **Response (200):** `{"message": "Teacher deleted successfully"}`

### Admin Profile

#### Get Admin Profile
- **Endpoint:** `GET /admin/profile`
- **Response (200):**
```json
{
  "id": 1,
  "username": "admin_user",
  "email": "admin@example.com",
  "role": "admin"
}
```

### Statistics

#### Get System Statistics
- **Endpoint:** `GET /admin/statistics`
- **Response (200):**
```json
{
  "total_students": 10,
  "total_teachers": 2,
  "total_admins": 1,
  "average_attendance": 15.5
}
```

---

## Teacher Routes (`/api/teacher`)
**All teacher routes require JWT token with teacher role**

Header:
```
Authorization: Bearer <jwt_token>
```

### Get My Students
- **Endpoint:** `GET /teacher/students`
- **Description:** Get all students assigned to the current teacher
- **Response (200):**
```json
{
  "students": [
    {
      "id": 1,
      "name": "Jane Doe",
      "email": "student@example.com",
      "date_of_birth": "2005-01-15",
      "attendance": 15,
      "enrolled_at": "2024-12-11 10:30:00"
    }
  ]
}
```

### Get Student Details (Teacher's Student)
- **Endpoint:** `GET /teacher/student/<student_id>`
- **Description:** Get details of a specific student taught by the current teacher
- **Response (200):**
```json
{
  "id": 1,
  "name": "Jane Doe",
  "email": "student@example.com",
  "date_of_birth": "2005-01-15",
  "attendance": 15,
  "enrolled_at": "2024-12-11 10:30:00",
  "teacher": {
    "id": 1,
    "name": "John Doe"
  }
}
```

### Get Teacher Profile
- **Endpoint:** `GET /teacher/profile`
- **Description:** Get current teacher's profile information
- **Response (200):**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "teacher@example.com",
  "date_of_hire": "2023-09-01 09:00:00",
  "total_students": 5
}
```

---

## Student Routes (`/api/student`)
**All student routes require JWT token with student role**

Header:
```
Authorization: Bearer <jwt_token>
```

### Get Student Profile
- **Endpoint:** `GET /student/profile`
- **Description:** Get current student's profile
- **Response (200):**
```json
{
  "id": 1,
  "name": "Jane Doe",
  "email": "student@example.com",
  "date_of_birth": "2005-01-15",
  "attendance": 15,
  "enrolled_at": "2024-12-11 10:30:00",
  "teacher": {
    "id": 1,
    "name": "John Doe"
  }
}
```

### Get Student's Teacher
- **Endpoint:** `GET /student/teacher`
- **Description:** Get information about the student's assigned teacher
- **Response (200):**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "teacher@example.com",
  "date_of_hire": "2023-09-01 09:00:00"
}
```

### Get Attendance
- **Endpoint:** `GET /student/attendance`
- **Description:** Get current student's attendance count
- **Response (200):**
```json
{
  "attendance": 15
}
```

---

## Error Responses

### 400 - Bad Request
```json
{
  "message": "Missing required fields" or relevant error message
}
```

### 401 - Unauthorized
```json
{
  "message": "Invalid credentials"
}
```

### 403 - Forbidden
```json
{
  "message": "Only admins can access this endpoint" or similar role-based message
}
```

### 404 - Not Found
```json
{
  "message": "Student/Teacher/Admin not found"
}
```

### 409 - Conflict
```json
{
  "message": "Email already exists" or "Username already exists"
}
```

---

## Testing Workflow

### 1. Register Admin
```
POST /api/auth/admin/register
{
  "username": "admin1",
  "email": "admin@example.com",
  "password": "admin123"
}
```

### 2. Login as Admin
```
POST /api/auth/admin/login
{
  "username": "admin1",
  "password": "admin123"
}
```
Save the `access_token` from response.

### 3. Register Teacher (as Admin with token)
```
POST /api/auth/teacher/register
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "teacher@example.com",
  "password": "teacher123"
}
```

### 4. Register Student (as Admin with token)
```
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

### 5. Login as Teacher
```
POST /api/auth/teacher/login
{
  "email": "teacher@example.com",
  "password": "teacher123"
}
```
Save the teacher's `access_token`.

### 6. Login as Student
```
POST /api/auth/student/login
{
  "email": "student@example.com",
  "password": "student123"
}
```
Save the student's `access_token`.

### 7. Admin: Update Student Attendance
```
PUT /api/admin/student/1/attendance
Authorization: Bearer <admin_token>
{
  "attendance": 20
}
```

### 8. Teacher: View Assigned Students
```
GET /api/teacher/students
Authorization: Bearer <teacher_token>
```

### 9. Student: View Own Profile
```
GET /api/student/profile
Authorization: Bearer <student_token>
```

---

## Key Features Demonstrated

✅ **Three User Roles:** Admin, Teacher, Student
✅ **JWT Authentication:** Secure token-based authentication
✅ **Bcrypt Hashing:** Secure password storage
✅ **Role-Based Access Control:** Different endpoints for different roles
✅ **SQLAlchemy ORM:** Database models with relationships
✅ **PyMySQL:** MySQL database connectivity
✅ **Error Handling:** Proper HTTP status codes and error messages
✅ **Attendance Management:** Only admins can update student attendance
