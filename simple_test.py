import requests
import json

# Simple test without Unicode characters to verify functionality

BASE_URL = "http://localhost:8000"

def test_endpoints():
    """Simple test to verify endpoints work"""

    print("Testing authentication endpoints...")

    # Test health check
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Health check: {response.status_code}")
    except Exception as e:
        print(f"Health check failed: {e}")
        return False

    # Test signup
    signup_data = {
        "email": "simple_test@example.com",
        "username": "simpletest",
        "password": "SimpleTest123!"
    }

    try:
        response = requests.post(
            f"{BASE_URL}/api/auth/signup",
            json=signup_data,
            headers={'Content-Type': 'application/json'}
        )

        print(f"Signup status: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            print(f"Signup response keys: {list(data.keys())}")
            print(f"User ID: {data.get('user', {}).get('id')}")
            print(f"Has token: {'token' in data}")
        elif response.status_code == 409:
            print("User already exists (OK)")
        else:
            print(f"Signup failed: {response.text}")
            return False

    except Exception as e:
        print(f"Signup error: {e}")
        return False

    # Test signin
    signin_data = {
        "email": "simple_test@example.com",
        "password": "SimpleTest123!"
    }

    try:
        response = requests.post(
            f"{BASE_URL}/api/auth/signin",
            json=signin_data,
            headers={'Content-Type': 'application/json'}
        )

        print(f"Signin status: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            print(f"Signin response keys: {list(data.keys())}")
            print(f"User ID: {data.get('user', {}).get('id')}")
            print(f"Has token: {'token' in data}")
            return True
        elif response.status_code == 401:
            print("Signin failed - wrong credentials")
            return False
        else:
            print(f"Signin failed: {response.text}")
            return False

    except Exception as e:
        print(f"Signin error: {e}")
        return False

if __name__ == "__main__":
    success = test_endpoints()
    print(f"\nAuthentication endpoints working: {success}")
    if success:
        print("The signup and signin forms should now work in the browser without Internal Server Error.")
    else:
        print("There are still issues with the authentication endpoints.")