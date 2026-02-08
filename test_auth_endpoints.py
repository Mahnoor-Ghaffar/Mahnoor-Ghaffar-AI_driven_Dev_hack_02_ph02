import requests
import json

# Test the authentication endpoints to verify they work without errors

BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test that the backend is running and accessible"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Health check: {response.status_code} - {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Health check failed: {e}")
        return False

def test_signup():
    """Test the signup endpoint"""
    try:
        signup_data = {
            "email": "testuser@example.com",
            "username": "testuser",
            "password": "TestPass123!"
        }

        response = requests.post(f"{BASE_URL}/api/auth/signup", json=signup_data)
        print(f"Signup test: {response.status_code}")

        if response.status_code == 200:
            print("Signup successful!")
            response_data = response.json()
            print(f"User created: {response_data.get('user', {}).get('username')}")
            return True
        elif response.status_code == 409:  # Conflict - user already exists
            print("User already exists (this is expected if running multiple times)")
            return True
        elif response.status_code == 400:  # Validation error
            print(f"Validation error: {response.json()}")
            return False
        else:
            print(f"Signup failed: {response.status_code}, Response: {response.text}")
            return False
    except Exception as e:
        print(f"Signup test failed with exception: {e}")
        return False

def test_signin():
    """Test the signin endpoint"""
    try:
        signin_data = {
            "email": "testuser@example.com",
            "password": "TestPass123!"
        }

        response = requests.post(f"{BASE_URL}/api/auth/signin", json=signin_data)
        print(f"Signin test: {response.status_code}")

        if response.status_code == 200:
            print("Signin successful!")
            response_data = response.json()
            print(f"User authenticated: {response_data.get('user', {}).get('username')}")
            return True
        elif response.status_code == 401:  # Unauthorized
            print("Signin failed - incorrect credentials")
            return False
        elif response.status_code == 400:  # Validation error
            print(f"Validation error: {response.json()}")
            return False
        else:
            print(f"Signin failed: {response.status_code}, Response: {response.text}")
            return False
    except Exception as e:
        print(f"Signin test failed with exception: {e}")
        return False

def main():
    print("Testing authentication endpoints...\n")

    # Test that the server is running
    if not test_health_check():
        print("Server is not accessible, exiting...")
        return

    print("\nTesting signup endpoint...")
    signup_success = test_signup()

    print("\nTesting signin endpoint...")
    signin_success = test_signin()

    print(f"\nResults:")
    print(f"- Signup test: {'PASSED' if signup_success else 'FAILED'}")
    print(f"- Signin test: {'PASSED' if signin_success else 'FAILED'}")

    if signup_success and signin_success:
        print("\n✅ Authentication endpoints are working correctly!")
        print("The signup and signin forms should work without errors in the browser.")
    else:
        print("\n❌ There are issues with the authentication endpoints.")

if __name__ == "__main__":
    main()