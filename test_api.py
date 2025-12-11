"""
Test script for Student Management System API
Run this script to test all endpoints
"""

import requests
import json

BASE_URL = "http://localhost:5000/api"

# Store tokens for use in authenticated requests
admin_token = None
teacher_token = None
student_token = None
teacher_id = None
student_id = None

def print_response(response, title=""):
    """Pretty print API response"""
    if title:
        print(f"\n{'='*60}")
        print(f"  {title}")
        print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")

def test_admin_registration():
    """Test admin registration"""
    print("\n" + "="*60)
    print("TESTING ADMIN REGISTRATION")
    print("="*60)
    
    payload = {
        "username": "admin1",
        "email": "admin@example.com",
        "password": "admin123"
    }
    
    response = requests.post(f"{BASE_URL}/auth/admin/register", json=payload)
    print_response(response, "Admin Registration")
    
    return response.status_code == 201

def test_admin_login():
    """Test admin login"""
    global admin_token
    
    print("\n" + "="*60)
    print("TESTING ADMIN LOGIN")
    print("="*60)
    
    payload = {
        "username": "admin1",
        "password": "admin123"
    }
    
    response = requests.post(f"{BASE_URL}/auth/admin/login", json=payload)
    print_response(response, "Admin Login")
    
    if response.status_code == 200:
        admin_token = response.json().get('access_token')
        print(f"\n✓ Admin token obtained: {admin_token[:30]}...")
        return True
    return False

def test_teacher_registration():
    """Test teacher registration"""
    print("\n" + "="*60)
    print("TESTING TEACHER REGISTRATION")
    print("="*60)
    
    payload = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "teacher@example.com",
        "password": "teacher123"
    }
    
    response = requests.post(f"{BASE_URL}/auth/teacher/register", json=payload)
    print_response(response, "Teacher Registration")
    
    return response.status_code == 201

def test_teacher_login():
    """Test teacher login"""
    global teacher_token, teacher_id
    
    print("\n" + "="*60)
    print("TESTING TEACHER LOGIN")
    print("="*60)
    
    payload = {
        "email": "teacher@example.com",
        "password": "teacher123"
    }
    
    response = requests.post(f"{BASE_URL}/auth/teacher/login", json=payload)
    print_response(response, "Teacher Login")
    
    if response.status_code == 200:
        data = response.json()
        teacher_token = data.get('access_token')
        teacher_id = data.get('teacher_id')
        print(f"\n✓ Teacher token obtained: {teacher_token[:30]}...")
        print(f"✓ Teacher ID: {teacher_id}")
        return True
    return False

def test_student_registration():
    """Test student registration"""
    global student_id
    
    print("\n" + "="*60)
    print("TESTING STUDENT REGISTRATION")
    print("="*60)
    
    payload = {
        "first_name": "Jane",
        "last_name": "Doe",
        "email": "student@example.com",
        "password": "student123",
        "teacher_id": 1,
        "date_of_birth": "2005-01-15"
    }
    
    response = requests.post(f"{BASE_URL}/auth/student/register", json=payload)
    print_response(response, "Student Registration")
    
    return response.status_code == 201

def test_student_login():
    """Test student login"""
    global student_token, student_id
    
    print("\n" + "="*60)
    print("TESTING STUDENT LOGIN")
    print("="*60)
    
    payload = {
        "email": "student@example.com",
        "password": "student123"
    }
    
    response = requests.post(f"{BASE_URL}/auth/student/login", json=payload)
    print_response(response, "Student Login")
    
    if response.status_code == 200:
        data = response.json()
        student_token = data.get('access_token')
        student_id = data.get('student_id')
        print(f"\n✓ Student token obtained: {student_token[:30]}...")
        print(f"✓ Student ID: {student_id}")
        return True
    return False

def test_admin_get_students():
    """Test admin getting all students"""
    print("\n" + "="*60)
    print("TESTING ADMIN GET ALL STUDENTS")
    print("="*60)
    
    headers = {"Authorization": f"Bearer {admin_token}"}
    response = requests.get(f"{BASE_URL}/admin/students", headers=headers)
    print_response(response, "Get All Students (Admin)")
    
    return response.status_code == 200

def test_admin_update_attendance():
    """Test admin updating student attendance"""
    print("\n" + "="*60)
    print("TESTING ADMIN UPDATE STUDENT ATTENDANCE")
    print("="*60)
    
    headers = {"Authorization": f"Bearer {admin_token}"}
    payload = {"attendance": 20}
    
    response = requests.put(f"{BASE_URL}/admin/student/{student_id}/attendance", 
                           json=payload, headers=headers)
    print_response(response, "Update Student Attendance (Admin)")
    
    return response.status_code == 200

def test_admin_get_teachers():
    """Test admin getting all teachers"""
    print("\n" + "="*60)
    print("TESTING ADMIN GET ALL TEACHERS")
    print("="*60)
    
    headers = {"Authorization": f"Bearer {admin_token}"}
    response = requests.get(f"{BASE_URL}/admin/teachers", headers=headers)
    print_response(response, "Get All Teachers (Admin)")
    
    return response.status_code == 200

def test_admin_statistics():
    """Test admin getting system statistics"""
    print("\n" + "="*60)
    print("TESTING ADMIN GET STATISTICS")
    print("="*60)
    
    headers = {"Authorization": f"Bearer {admin_token}"}
    response = requests.get(f"{BASE_URL}/admin/statistics", headers=headers)
    print_response(response, "System Statistics (Admin)")
    
    return response.status_code == 200

def test_teacher_get_students():
    """Test teacher getting their students"""
    print("\n" + "="*60)
    print("TESTING TEACHER GET THEIR STUDENTS")
    print("="*60)
    
    headers = {"Authorization": f"Bearer {teacher_token}"}
    response = requests.get(f"{BASE_URL}/teacher/students", headers=headers)
    print_response(response, "Get My Students (Teacher)")
    
    return response.status_code == 200

def test_teacher_profile():
    """Test teacher getting their profile"""
    print("\n" + "="*60)
    print("TESTING TEACHER GET PROFILE")
    print("="*60)
    
    headers = {"Authorization": f"Bearer {teacher_token}"}
    response = requests.get(f"{BASE_URL}/teacher/profile", headers=headers)
    print_response(response, "Get Teacher Profile")
    
    return response.status_code == 200

def test_student_profile():
    """Test student getting their profile"""
    print("\n" + "="*60)
    print("TESTING STUDENT GET PROFILE")
    print("="*60)
    
    headers = {"Authorization": f"Bearer {student_token}"}
    response = requests.get(f"{BASE_URL}/student/profile", headers=headers)
    print_response(response, "Get Student Profile")
    
    return response.status_code == 200

def test_student_get_teacher():
    """Test student getting their teacher info"""
    print("\n" + "="*60)
    print("TESTING STUDENT GET TEACHER INFO")
    print("="*60)
    
    headers = {"Authorization": f"Bearer {student_token}"}
    response = requests.get(f"{BASE_URL}/student/teacher", headers=headers)
    print_response(response, "Get Teacher (Student)")
    
    return response.status_code == 200

def test_student_get_attendance():
    """Test student getting their attendance"""
    print("\n" + "="*60)
    print("TESTING STUDENT GET ATTENDANCE")
    print("="*60)
    
    headers = {"Authorization": f"Bearer {student_token}"}
    response = requests.get(f"{BASE_URL}/student/attendance", headers=headers)
    print_response(response, "Get Student Attendance")
    
    return response.status_code == 200

def test_role_based_access():
    """Test that students cannot access admin endpoints"""
    print("\n" + "="*60)
    print("TESTING ROLE-BASED ACCESS CONTROL")
    print("="*60)
    
    headers = {"Authorization": f"Bearer {student_token}"}
    response = requests.get(f"{BASE_URL}/admin/students", headers=headers)
    print_response(response, "Student Trying to Access Admin Endpoint (Should be 403)")
    
    success = response.status_code == 403
    if success:
        print("\n✓ Role-based access control working correctly!")
    return success

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("STUDENT MANAGEMENT SYSTEM - API TESTS")
    print("="*60)
    
    test_results = []
    
    # Test registration and login
    test_results.append(("Admin Registration", test_admin_registration()))
    test_results.append(("Admin Login", test_admin_login()))
    test_results.append(("Teacher Registration", test_teacher_registration()))
    test_results.append(("Teacher Login", test_teacher_login()))
    test_results.append(("Student Registration", test_student_registration()))
    test_results.append(("Student Login", test_student_login()))
    
    # Test admin endpoints
    test_results.append(("Admin: Get All Students", test_admin_get_students()))
    test_results.append(("Admin: Update Attendance", test_admin_update_attendance()))
    test_results.append(("Admin: Get All Teachers", test_admin_get_teachers()))
    test_results.append(("Admin: Get Statistics", test_admin_statistics()))
    
    # Test teacher endpoints
    test_results.append(("Teacher: Get Students", test_teacher_get_students()))
    test_results.append(("Teacher: Get Profile", test_teacher_profile()))
    
    # Test student endpoints
    test_results.append(("Student: Get Profile", test_student_profile()))
    test_results.append(("Student: Get Teacher", test_student_get_teacher()))
    test_results.append(("Student: Get Attendance", test_student_get_attendance()))
    
    # Test access control
    test_results.append(("Role-Based Access Control", test_role_based_access()))
    
    # Print summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    for test_name, result in test_results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:8} | {test_name}")
    
    passed = sum(1 for _, result in test_results if result)
    total = len(test_results)
    
    print(f"\n{'='*60}")
    print(f"TOTAL: {passed}/{total} tests passed")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    main()
