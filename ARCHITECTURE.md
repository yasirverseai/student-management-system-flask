# System Architecture & Flow Diagrams

## User Types & Permissions Matrix

```
┌─────────────────────────────────────────────────────────────────────┐
│                    ROLE-BASED ACCESS CONTROL                         │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ADMIN                                                               │
│  ├─ Login/Register              ✅ Full Control                     │
│  ├─ View All Students           ✅ Can view                         │
│  ├─ View All Teachers           ✅ Can view                         │
│  ├─ Update Student Attendance   ✅ **ONLY ADMIN**                  │
│  ├─ Delete Students             ✅ Can delete                       │
│  ├─ Delete Teachers             ✅ Can delete                       │
│  └─ View Statistics             ✅ Can view                         │
│                                                                       │
│  TEACHER                                                             │
│  ├─ Login/Register              ✅ Can do                          │
│  ├─ View Assigned Students      ✅ Can view own students            │
│  ├─ View Student Attendance     ✅ Can view (read-only)            │
│  ├─ Update Student Attendance   ❌ FORBIDDEN (403)                 │
│  ├─ View Teacher Profile        ✅ Can view own                    │
│  └─ Delete Students             ❌ FORBIDDEN (403)                 │
│                                                                       │
│  STUDENT                                                             │
│  ├─ Login/Register              ✅ Can do                          │
│  ├─ View Own Profile            ✅ Can view                         │
│  ├─ View Own Attendance         ✅ Can view                         │
│  ├─ View Assigned Teacher       ✅ Can view                         │
│  ├─ View Other Students         ❌ FORBIDDEN (403)                 │
│  └─ Update Attendance           ❌ FORBIDDEN (403)                 │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

## Authentication Flow

```
┌──────────────────────────────────────────────────────────────────────┐
│                     AUTHENTICATION SEQUENCE                            │
└──────────────────────────────────────────────────────────────────────┘

1. USER REGISTRATION
   ┌─────────────────────┐
   │ POST /auth/admin    │
   │ POST /auth/teacher  │
   │ POST /auth/student  │
   └──────────┬──────────┘
              │
              ▼
   ┌──────────────────────────────────┐
   │ Input Validation                 │
   │ - Check required fields          │
   │ - Check email uniqueness         │
   │ - Verify teacher exists (students)
   └──────────┬───────────────────────┘
              │
              ▼
   ┌──────────────────────────────────┐
   │ Bcrypt Hash Password             │
   │ password_hash = bcrypt.hash()    │
   └──────────┬───────────────────────┘
              │
              ▼
   ┌──────────────────────────────────┐
   │ Store User in Database           │
   │ db.session.add(user)             │
   │ db.session.commit()              │
   └──────────┬───────────────────────┘
              │
              ▼
   ┌──────────────────────────────────┐
   │ Return 201 Created               │
   │ {"message": "Registered..."}     │
   └──────────────────────────────────┘


2. USER LOGIN
   ┌──────────────────────┐
   │ POST /auth/login     │
   │ {email, password}    │
   └──────────┬───────────┘
              │
              ▼
   ┌──────────────────────────────────┐
   │ Query User from Database         │
   │ user = User.query.filter_by()    │
   └──────────┬───────────────────────┘
              │
              ▼
   ┌──────────────────────────────────┐
   │ Verify Password                  │
   │ bcrypt.check(input, hash)        │
   └──────────┬───────────────────────┘
              │
        ┌─────┴─────────┐
        │               │
      ✅ Match         ❌ No Match
        │               │
        ▼               ▼
   ┌──────────┐  ┌──────────────┐
   │Create    │  │Return 401    │
   │JWT Token │  │Unauthorized  │
   └────┬─────┘  └──────────────┘
        │
        ▼
   ┌─────────────────────────────────┐
   │ Token = create_access_token(     │
   │   identity = {                  │
   │     'id': user.id,              │
   │     'role': user.role           │
   │   }                             │
   │ )                               │
   └────┬────────────────────────────┘
        │
        ▼
   ┌──────────────────────────────────┐
   │ Return 200 OK                    │
   │ {                                │
   │   "access_token": "JWT...",      │
   │   "role": "admin",               │
   │   "id": 1                        │
   │ }                                │
   └──────────────────────────────────┘


3. PROTECTED ENDPOINT ACCESS
   ┌────────────────────────────────────┐
   │ GET /api/admin/students            │
   │ Authorization: Bearer JWT_TOKEN    │
   └────────────────┬───────────────────┘
                    │
                    ▼
          ┌──────────────────────────┐
          │ @jwt_required() check    │
          │ - Verify token validity  │
          │ - Decode JWT             │
          └──────────┬───────────────┘
                     │
              ┌──────┴──────┐
              │             │
          ✅ Valid      ❌ Invalid/Expired
              │             │
              ▼             ▼
          ┌──────────┐  ┌────────────┐
          │@admin    │  │Return 401  │
          │_required │  │Unauthorized│
          │ check    │  └────────────┘
          └────┬─────┘
               │
         ┌─────┴──────┐
         │            │
      ✅ Admin    ❌ Not Admin
         │            │
         ▼            ▼
    ┌───────────┐ ┌────────────┐
    │Execute    │ │Return 403  │
    │endpoint   │ │Forbidden   │
    └───┬───────┘ └────────────┘
        │
        ▼
    ┌──────────────────┐
    │Query database    │
    │Process request   │
    │Return 200 OK     │
    └──────────────────┘
```

## Database Schema & Relationships

```
┌──────────────────────────────────────────────────────────────────┐
│                      DATABASE SCHEMA                              │
└──────────────────────────────────────────────────────────────────┘

┌───────────────────────┐     ┌──────────────────────────┐
│     ADMINS            │     │      TEACHERS            │
├───────────────────────┤     ├──────────────────────────┤
│ id (PK)       ────────┼─────┼──◄ teacher_id (FK)       │
│ username (U)          │  1  │ id (PK)                  │
│ email (U)             │  │  │ first_name               │
│ password_hash         │  │  │ last_name                │
│ role                  │  │  │ email (U)                │
└───────────────────────┘  │  │ password_hash            │
                           │  │ date_of_hire             │
                           │  └──┬──────────────────────┘
                           │     │
                          1│    │Many
                           │     │
                           │  ┌──┴──────────────────────┐
                           │  │    STUDENTS            │
                           │  ├────────────────────────┤
                           └──┼─ teacher_id (FK) ─────┤
                              │ id (PK)                │
                              │ first_name             │
                              │ last_name              │
                              │ email (U)              │
                              │ password_hash          │
                              │ date_of_birth          │
                              │ attendance (default: 0)│
                              │ enrolled_at            │
                              └────────────────────────┘

RELATIONSHIPS:
  • 1 Teacher → Many Students (One-to-Many)
  • Student.teacher_id → Foreign Key to Teachers.id
```

## Request/Response Flow

```
┌──────────────────────────────────────────────────────────────────┐
│                    API REQUEST FLOW                               │
└──────────────────────────────────────────────────────────────────┘

CLIENT REQUEST
     │
     ▼
┌──────────────────────┐
│ HTTP Request         │
│ Method: POST/GET/etc │
│ Endpoint: /api/...   │
│ Headers: {...}       │
│ Body: {...}          │
└─────────┬────────────┘
          │
          ▼
┌──────────────────────────────────┐
│ Flask Route Handler              │
│ @app.route('/...')               │
└─────────┬────────────────────────┘
          │
          ▼
┌──────────────────────────────────┐
│ @jwt_required() (if protected)    │
│ Extract & Verify JWT Token       │
│ Check Token Expiration           │
│ Decode Identity Claims           │
└─────────┬────────────────────────┘
          │
          ▼
┌──────────────────────────────────┐
│ Role Check (if role-protected)   │
│ @admin_required()                │
│ Check: identity['role'] == 'admin'
└─────────┬────────────────────────┘
          │
          ▼
┌──────────────────────────────────┐
│ Input Validation                 │
│ - Check required fields          │
│ - Validate data types            │
│ - Prevent empty/null values      │
└─────────┬────────────────────────┘
          │
          ▼
┌──────────────────────────────────┐
│ Database Operation               │
│ - Query: User.query.get()        │
│ - Create: db.session.add()       │
│ - Update: obj.field = value      │
│ - Delete: db.session.delete()    │
│ db.session.commit()              │
└─────────┬────────────────────────┘
          │
          ▼
┌──────────────────────────────────┐
│ Response Generation              │
│ jsonify({...})                   │
│ HTTP Status Code                 │
└─────────┬────────────────────────┘
          │
          ▼
CLIENT RESPONSE
     │
     ▼
┌──────────────────────────────────┐
│ JSON Response                    │
│ Status: 200/201/400/401/403...  │
│ Body: {"message": "..."}         │
└──────────────────────────────────┘
```

## Password Hashing Flow

```
┌──────────────────────────────────────────────────────────────────┐
│              BCRYPT PASSWORD HASHING & VERIFICATION               │
└──────────────────────────────────────────────────────────────────┘

REGISTRATION:
┌──────────────────────┐
│ User enters password │
│ "secure_password"    │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────────────────┐
│ admin.set_password("secure_...")  │
└──────────┬───────────────────────┘
           │
           ▼
┌──────────────────────────────────┐
│ bcrypt.generate_password_hash()   │
│ - Generate random salt            │
│ - Hash password with salt         │
│ - Output: $2b$12$xX...ZZ (60 chr) │
└──────────┬───────────────────────┘
           │
           ▼
┌──────────────────────────────────┐
│ Store hash in database           │
│ admin.password_hash =            │
│ "$2b$12$xX...ZZ"                 │
└──────────────────────────────────┘


LOGIN:
┌──────────────────────────────────┐
│ User enters password              │
│ "secure_password"                 │
└──────────┬───────────────────────┘
           │
           ▼
┌──────────────────────────────────┐
│ admin.check_password("secure...") │
└──────────┬───────────────────────┘
           │
           ▼
┌──────────────────────────────────┐
│ bcrypt.check_password_hash()      │
│ - Take input password             │
│ - Compare with stored hash        │
│ - Extract salt from stored hash   │
│ - Apply same operations           │
│ - Compare outputs                 │
└──────────┬───────────────────────┘
           │
      ┌────┴────┐
      │          │
  ✅ Match  ❌ No Match
      │          │
      ▼          ▼
   Create    Deny Login
   JWT       Return 401
```

## Attendance Modification Flow (Admin Only)

```
┌──────────────────────────────────────────────────────────────────┐
│            ATTENDANCE MODIFICATION (ADMIN ONLY)                   │
└──────────────────────────────────────────────────────────────────┘

PUT /api/admin/student/{id}/attendance
│
├─ @admin_required decorator
│  └─ Verify role = 'admin'
│     ├─ YES → Continue
│     └─ NO → Return 403 Forbidden ❌
│
├─ Validate request body
│  └─ Check 'attendance' field exists
│     ├─ YES → Continue
│     └─ NO → Return 400 Bad Request ❌
│
├─ Query Student from database
│  ├─ Student found → Continue
│  └─ NOT found → Return 404 Not Found ❌
│
├─ Parse attendance value
│  ├─ Valid integer → Continue
│  └─ Invalid → Return 400 Bad Request ❌
│
├─ Validate attendance >= 0
│  ├─ YES → Continue
│  └─ NO → Return 400 Bad Request ❌
│
├─ Update student.attendance = value
│
├─ Commit to database
│  └─ db.session.commit()
│
└─ Return 200 OK
   {
     "message": "Attendance updated successfully",
     "student": "Jane Doe",
     "attendance": 20
   }
```

## Security Implementation Summary

```
┌──────────────────────────────────────────────────────────────────┐
│                 SECURITY LAYERS                                   │
└──────────────────────────────────────────────────────────────────┘

Layer 1: PASSWORD SECURITY
    ├─ Passwords never stored in plain text
    ├─ Bcrypt hashing with random salt
    ├─ One-way function (cannot reverse)
    └─ Different hash each time (salt variation)

Layer 2: AUTHENTICATION
    ├─ Username/Email + Password verification
    ├─ Bcrypt comparison of input vs stored
    ├─ JWT token generation on success
    └─ Token contains role information

Layer 3: AUTHORIZATION
    ├─ JWT token verification
    ├─ Token expiration check (1 hour)
    ├─ Role-based access control
    └─ Endpoint-level permission checks

Layer 4: DATA VALIDATION
    ├─ Input validation (required fields)
    ├─ Type checking (email format, integers)
    ├─ Uniqueness constraints (email, username)
    └─ Relationship verification (teacher exists)

Layer 5: ERROR HANDLING
    ├─ Proper HTTP status codes
    ├─ Detailed error messages
    ├─ No sensitive information exposure
    └─ Logging for audit trail
```

## Summary

This architecture ensures:
- ✅ Secure password storage with Bcrypt
- ✅ Token-based authentication with JWT
- ✅ Role-based access control
- ✅ Proper data relationships
- ✅ Comprehensive error handling
- ✅ Attendance management by admins only
