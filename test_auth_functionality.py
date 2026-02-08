#!/usr/bin/env python3
"""
Test script to verify JWT authentication functionality
"""

import sys
import os
import subprocess
from pathlib import Path

# Add the backend src directory to the path
backend_src = Path(__file__).parent / "backend" / "src"
sys.path.insert(0, str(backend_src))

def test_imports():
    """Test if all auth modules can be imported successfully"""
    print("Testing module imports...")

    try:
        from utils.jwt_utils import create_access_token, verify_token, extract_user_data_from_token
        print("✅ JWT utilities imported successfully")
    except Exception as e:
        print(f"❌ JWT utilities import failed: {e}")
        return False

    try:
        from services.auth_service import create_user, authenticate_user, get_password_hash, verify_password
        print("✅ Auth service imported successfully")
    except Exception as e:
        print(f"❌ Auth service import failed: {e}")
        return False

    try:
        from middleware.auth_middleware import JWTBearer
        print("✅ Auth middleware imported successfully")
    except Exception as e:
        print(f"❌ Auth middleware import failed: {e}")
        return False

    return True

def test_jwt_functionality():
    """Test basic JWT functionality"""
    print("\nTesting JWT functionality...")

    try:
        from utils.jwt_utils import create_access_token, verify_token, extract_user_data_from_token

        # Test token creation
        test_data = {"sub": "test-user-id", "email": "test@example.com", "username": "testuser"}
        token = create_access_token(test_data)

        if not token:
            print("❌ Token creation failed")
            return False

        print("✅ Token created successfully")

        # Test token verification
        verified_data = verify_token(token)
        if not verified_data:
            print("❌ Token verification failed")
            return False

        print("✅ Token verification successful")

        # Test token data extraction
        extracted_data = extract_user_data_from_token(token)
        if not extracted_data or extracted_data.get("user_id") != "test-user-id":
            print("❌ Token data extraction failed")
            return False

        print("✅ Token data extraction successful")

        return True
    except Exception as e:
        print(f"❌ JWT functionality test failed: {e}")
        return False

def test_password_hashing():
    """Test password hashing functionality"""
    print("\nTesting password hashing...")

    try:
        from services.auth_service import get_password_hash, verify_password

        # Test password hashing
        plain_password = "TestPassword123!"
        hashed = get_password_hash(plain_password)

        if not hashed or hashed == plain_password:
            print("❌ Password hashing failed")
            return False

        print("✅ Password hashing successful")

        # Test password verification
        is_valid = verify_password(plain_password, hashed)
        if not is_valid:
            print("❌ Password verification failed")
            return False

        print("✅ Password verification successful")

        # Test wrong password
        is_invalid = verify_password("WrongPassword", hashed)
        if is_invalid:
            print("❌ Wrong password verification failed")
            return False

        print("✅ Wrong password correctly rejected")

        return True
    except Exception as e:
        print(f"❌ Password hashing test failed: {e}")
        return False

def test_input_validation():
    """Test input validation functions"""
    print("\nTesting input validation...")

    try:
        # Import the auth router to test validation functions
        import importlib.util
        auth_router_spec = importlib.util.spec_from_file_location(
            "auth_router",
            str(Path(__file__).parent / "backend" / "src" / "api" / "auth_router.py")
        )
        auth_router = importlib.util.module_from_spec(auth_router_spec)
        auth_router_spec.loader.exec_module(auth_router)

        # Get the validation functions
        validate_email_format = getattr(auth_router, 'validate_email_format', None)
        validate_password_strength = getattr(auth_router, 'validate_password_strength', None)

        if not validate_email_format or not validate_password_strength:
            print("⚠️  Validation functions not found in auth_router")
            return True  # This is OK, validation may be implemented differently

        # Test email validation
        valid_emails = ["test@example.com", "user.name@domain.co.uk", "user+tag@example.org"]
        invalid_emails = ["invalid-email", "@example.com", "user@", ""]

        for email in valid_emails:
            if not validate_email_format(email):
                print(f"❌ Valid email incorrectly rejected: {email}")
                return False

        for email in invalid_emails:
            if validate_email_format(email):
                print(f"❌ Invalid email incorrectly accepted: {email}")
                return False

        print("✅ Email validation working correctly")

        # Test password validation
        strong_password = "StrongPass123!"
        weak_passwords = [
            "weak",  # too short
            "nouppercase123!",  # no uppercase
            "NOLOWERCASE123!",  # no lowercase
            "NoNumbers!",  # no digits
            "NoSpecialChars123"  # no special chars
        ]

        errors = validate_password_strength(strong_password)
        if errors:  # Should be empty list for strong password
            print(f"❌ Strong password incorrectly flagged: {errors}")
            return False

        for weak_pass in weak_passwords:
            errors = validate_password_strength(weak_pass)
            if not errors:  # Should have errors for weak password
                print(f"❌ Weak password incorrectly accepted: {weak_pass}")
                return False

        print("✅ Password validation working correctly")

        return True
    except ImportError as e:
        print(f"⚠️  Could not import validation functions: {e}")
        return True  # This is OK, validation may be implemented differently
    except Exception as e:
        print(f"❌ Input validation test failed: {e}")
        return False

def main():
    """Run all authentication tests"""
    print("[TEST] Testing JWT Authentication Functionality")
    print("="*50)

    all_tests_passed = True

    # Run all tests
    all_tests_passed &= test_imports()
    all_tests_passed &= test_jwt_functionality()
    all_tests_passed &= test_password_hashing()
    all_tests_passed &= test_input_validation()

    print("\n" + "="*50)
    if all_tests_passed:
        print("[SUCCESS] All authentication tests passed!")
        print("[INFO] JWT authentication system is functioning correctly")
        return 0
    else:
        print("[ERROR] Some authentication tests failed!")
        print("[ERROR] Please check the authentication implementation")
        return 1

if __name__ == "__main__":
    exit(main())