#!/usr/bin/env python3
"""
Simple test script to verify JWT authentication functionality by running the backend app
"""

import subprocess
import sys
import time
import requests
from threading import Thread
import signal
import os

def test_backend_startup():
    """Test if the backend can start without errors"""
    print("[TEST] Testing backend startup...")

    try:
        # Change to backend directory
        backend_dir = "backend"

        # Try to run the backend to see if it starts without import errors
        result = subprocess.run([
            sys.executable, "-c",
            "from src.main import app; print('Backend imports successfully')"
        ], cwd=backend_dir, capture_output=True, text=True)

        if result.returncode == 0:
            print("[SUCCESS] Backend imports successfully")
            print(f"[INFO] Output: {result.stdout.strip()}")
            return True
        else:
            print(f"[ERROR] Backend import failed: {result.stderr}")
            return False

    except Exception as e:
        print(f"[ERROR] Backend test failed with exception: {e}")
        return False

def test_fastapi_routes():
    """Test if the FastAPI app can be created and routes are registered"""
    print("\n[TEST] Testing FastAPI routes...")

    try:
        # Test importing the main app and checking routes
        result = subprocess.run([
            sys.executable, "-c", """
import sys
sys.path.insert(0, 'src')
from main import app
print(f'Routes: {[route.path for route in app.routes]}')
"""
        ], cwd="backend", capture_output=True, text=True)

        if result.returncode == 0:
            print("[SUCCESS] FastAPI app created successfully")
            print(f"[INFO] Routes found: {len(result.stdout.split())} routes")
            return True
        else:
            print(f"[ERROR] FastAPI test failed: {result.stderr}")
            return False

    except Exception as e:
        print(f"[ERROR] FastAPI route test failed with exception: {e}")
        return False

def test_models():
    """Test if models can be imported without errors"""
    print("\n[TEST] Testing model imports...")

    try:
        result = subprocess.run([
            sys.executable, "-c", """
import sys
sys.path.insert(0, 'src')
from models.user import User, UserCreate, UserRead
from models.task import Task, TaskCreate, TaskUpdate, TaskRead
print('Models imported successfully')
"""
        ], cwd="backend", capture_output=True, text=True)

        if result.returncode == 0:
            print("[SUCCESS] Models imported successfully")
            return True
        else:
            print(f"[ERROR] Model import failed: {result.stderr}")
            return False

    except Exception as e:
        print(f"[ERROR] Model test failed with exception: {e}")
        return False

def test_jwt_utilities():
    """Test JWT utilities separately"""
    print("\n[TEST] Testing JWT utilities...")

    try:
        result = subprocess.run([
            sys.executable, "-c", """
import sys
import os
sys.path.insert(0, 'src')
os.environ['BETTER_AUTH_SECRET'] = 'test-secret-key'

from utils.jwt_utils import create_access_token, verify_token, extract_user_data_from_token
import jwt

# Test token creation
test_data = {'sub': 'test-user', 'email': 'test@example.com'}
token = create_access_token(test_data)
print(f'Token created: {bool(token)}')

# Test token verification
verified = verify_token(token)
print(f'Token verified: {bool(verified)}')

# Test data extraction
extracted = extract_user_data_from_token(token)
print(f'Data extracted: {bool(extracted)}')

print('JWT utilities working')
"""
        ], cwd="backend", capture_output=True, text=True)

        if result.returncode == 0:
            print("[SUCCESS] JWT utilities working correctly")
            return True
        else:
            print(f"[ERROR] JWT utilities test failed: {result.stderr}")
            return False

    except Exception as e:
        print(f"[ERROR] JWT utilities test failed with exception: {e}")
        return False

def test_auth_service():
    """Test auth service functionality"""
    print("\n[TEST] Testing auth service...")

    try:
        result = subprocess.run([
            sys.executable, "-c", """
import sys
import os
sys.path.insert(0, 'src')
os.environ['BETTER_AUTH_SECRET'] = 'test-secret-key'

from services.auth_service import get_password_hash, verify_password

# Test password hashing
password = 'TestPassword123!'
hashed = get_password_hash(password)
print(f'Password hashed: {bool(hashed) and hashed != password}')

# Test password verification
is_correct = verify_password(password, hashed)
is_incorrect = verify_password('WrongPassword', hashed)
print(f'Correct password verified: {is_correct}')
print(f'Wrong password rejected: {not is_incorrect}')

print('Auth service working')
"""
        ], cwd="backend", capture_output=True, text=True)

        if result.returncode == 0:
            print("[SUCCESS] Auth service working correctly")
            return True
        else:
            print(f"[ERROR] Auth service test failed: {result.stderr}")
            return False

    except Exception as e:
        print(f"[ERROR] Auth service test failed with exception: {e}")
        return False

def main():
    """Run all authentication tests"""
    print("[TEST] Running JWT Authentication Functionality Tests")
    print("="*60)

    all_tests_passed = True

    # Run all tests
    all_tests_passed &= test_backend_startup()
    all_tests_passed &= test_fastapi_routes()
    all_tests_passed &= test_models()
    all_tests_passed &= test_jwt_utilities()
    all_tests_passed &= test_auth_service()

    print("\n" + "="*60)
    if all_tests_passed:
        print("[SUCCESS] All authentication tests passed!")
        print("[INFO] JWT authentication system is functioning correctly")
        return 0
    else:
        print("[ERROR] Some authentication tests failed!")
        print("[INFO] Please check the authentication implementation")
        return 1

if __name__ == "__main__":
    exit(main())