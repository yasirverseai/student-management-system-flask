# Quick Reference Guide - Student Management System

## Setup & Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create MySQL database
# In MySQL: CREATE DATABASE student_management_system;

# 3. Run the application
python app.py

# 4. In another terminal, run tests
python test_api.py
```

## Common cURL Commands for Testing

### Admin Operations

**Register Admin:**
```bash
curl -X POST http://localhost:5000/api/auth/admin/register \
  -H "Content-Type: application/json" \
  -d '{"username":"admin1","email":"admin@example.com","password":"admin123"}'
```

**Login Admin:**
```bash
curl -X POST http://localhost:5000/api/auth/admin/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin1","password":"admin123"}'
```

**View All Students (replace TOKEN with actual token):**
```bash
curl -X GET http://localhost:5000/api/admin/students \
  -H "Authorization: Bearer TOKEN"
```

**Update Student Attendance (student_id=1, attendance=20):**
```bash
curl -X PUT http://localhost:5000/api/admin/student/1/attendance \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"attendance":20}'
```

**Get System Statistics:**
```bash
curl -X GET http://localhost:5000/api/admin/statistics \
  -H "Authorization: Bearer TOKEN"
```

### Teacher Operations

**Register Teacher:**
```bash
curl -X POST http://localhost:5000/api/auth/teacher/register \
  -H "Content-Type: application/json" \
  -d '{"first_name":"John","last_name":"Doe","email":"teacher@example.com","password":"teacher123"}'
```

**Login Teacher:**
```bash
curl -X POST http://localhost:5000/api/auth/teacher/login \
  -H "Content-Type: application/json" \
  -d '{"email":"teacher@example.com","password":"teacher123"}'
```

**View My Students:**
```bash
curl -X GET http://localhost:5000/api/teacher/students \
  -H "Authorization: Bearer TOKEN"
```

**Get Student Details:**
```bash
curl -X GET http://localhost:5000/api/teacher/student/1 \
  -H "Authorization: Bearer TOKEN"
```

### Student Operations

**Register Student (requires valid teacher_id):**
```bash
curl -X POST http://localhost:5000/api/auth/student/register \
  -H "Content-Type: application/json" \
  -d '{"first_name":"Jane","last_name":"Doe","email":"student@example.com","password":"student123","teacher_id":1,"date_of_birth":"2005-01-15"}'
```

**Login Student:**
```bash
curl -X POST http://localhost:5000/api/auth/student/login \
  -H "Content-Type: application/json" \
  -d '{"email":"student@example.com","password":"student123"}'
```

**View My Profile:**
```bash
curl -X GET http://localhost:5000/api/student/profile \
  -H "Authorization: Bearer TOKEN"
```

**View Teacher Info:**
```bash
curl -X GET http://localhost:5000/api/student/teacher \
  -H "Authorization: Bearer TOKEN"
```

**View Attendance:**
```bash
curl -X GET http://localhost:5000/api/student/attendance \
  -H "Authorization: Bearer TOKEN"
```

## Using Postman

1. Create a new collection
2. For authenticated requests, add header:
   - Key: `Authorization`
   - Value: `Bearer <paste_your_token_here>`
3. Test endpoints from API_DOCUMENTATION.md

## Key Learning Points

### 1. Role-Based Access Control (RBAC)
- Admin can: manage students/teachers, update attendance
- Teacher can: view assigned students
- Student can: view own profile

### 2. JWT Authentication
- Tokens expire in 1 hour (configurable)
- Tokens contain user ID and role
- All protected endpoints require valid token

### 3. Bcrypt Password Hashing
- Passwords never stored in plain text
- `set_password()` hashes before storing
- `check_password()` verifies on login

### 4. SQLAlchemy Relationships
- One Teacher → Many Students
- Student has Foreign Key to Teacher
- Models use relationships for easy access

### 5. HTTP Status Codes Used
- 200: Success (GET/PUT)
- 201: Created (POST registration)
- 400: Bad Request (invalid input)
- 401: Unauthorized (wrong password)
- 403: Forbidden (insufficient role)
- 404: Not Found (resource doesn't exist)
- 409: Conflict (duplicate email/username)

## File Reference

| File | Purpose |
|------|---------|
| `app.py` | Entry point, creates Flask app |
| `src/__init__.py` | App factory, registers blueprints |
| `src/db.py` | SQLAlchemy database instance |
| `src/extentions.py` | Bcrypt and JWT extensions |
| `src/models/admin.py` | Admin user model with password methods |
| `src/models/teacher.py` | Teacher model with relationships |
| `src/models/student.py` | Student model with attendance |
| `src/routes/auth.py` | Login/register for all user types |
| `src/routes/admin.py` | Admin-only management endpoints |
| `src/routes/teacher.py` | Teacher-specific endpoints |
| `src/routes/student.py` | Student-specific endpoints |
| `test_api.py` | Automated test script |
| `API_DOCUMENTATION.md` | Complete endpoint documentation |
| `README.md` | Project overview and setup |

## Troubleshooting

**Database Connection Error:**
- Ensure MySQL is running
- Check credentials in `src/__init__.py`
- Verify database exists

**JWT Token Error:**
- Token may have expired (max 1 hour)
- Login again to get new token
- Include "Bearer " prefix in Authorization header

**Role Access Denied:**
- Check you're using correct token for your role
- Admin endpoints require admin role
- Teacher endpoints require teacher role
- Student endpoints require student role

**Email Already Exists Error:**
- Use unique email for each user
- Or test with different data in test_api.py

## Database Schema

**admins table:**
- id (PK)
- username (UNIQUE)
- email (UNIQUE)
- password_hash
- role

**teachers table:**
- id (PK)
- first_name
- last_name
- email (UNIQUE)
- password_hash
- date_of_hire

**students table:**
- id (PK)
- first_name
- last_name
- email (UNIQUE)
- password_hash
- date_of_birth
- attendance
- enrolled_at
- teacher_id (FK → teachers.id)

## Important Security Notes

⚠️ **For Development Only:**
- This setup is for learning purposes
- Change `JWT_SECRET_KEY` in production
- Use environment variables for sensitive data
- Enable HTTPS in production
- Add rate limiting for login attempts
- Implement refresh tokens for longer sessions
