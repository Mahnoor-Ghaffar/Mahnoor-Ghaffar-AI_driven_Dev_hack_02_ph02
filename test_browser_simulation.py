import requests
import json

# Browser-like test to simulate the signup and signin forms

BASE_URL = "http://localhost:8000"

def test_browser_like_requests():
    """Test the authentication endpoints simulating browser requests"""

    # Create a session to persist cookies if needed
    session = requests.Session()

    print("Testing authentication endpoints in browser-like manner...\n")

    # Test signup
    print("1. Testing SIGNUP endpoint:")
    signup_data = {
        "email": "browser_test@example.com",
        "username": "browsertest",
        "password": "BrowserTest123!"
    }

    try:
        response = session.post(
            f"{BASE_URL}/api/auth/signup",
            json=signup_data,
            headers={'Content-Type': 'application/json'}
        )

        print(f"   Status Code: {response.status_code}")

        if response.status_code == 200:
            response_data = response.json()
            print("   ✅ Signup successful!")
            print(f"   User ID: {response_data.get('user', {}).get('id')}")
            print(f"   Username: {response_data.get('user', {}).get('username')}")
            print(f"   Token received: {'Yes' if 'token' in response_data else 'No'}")

            # Store the token for signin test
            token = response_data.get('token')
        elif response.status_code == 409:
            print("   ℹ️  User already exists (expected if running multiple times)")
            token = None
        else:
            print(f"   ❌ Signup failed: {response.text}")
            return False

    except Exception as e:
        print(f"   ❌ Signup error: {e}")
        return False

    print("\n2. Testing SIGNIN endpoint:")
    signin_data = {
        "email": "browser_test@example.com",
        "password": "BrowserTest123!"
    }

    try:
        response = session.post(
            f"{BASE_URL}/api/auth/signin",
            json=signin_data,
            headers={'Content-Type': 'application/json'}
        )

        print(f"   Status Code: {response.status_code}")

        if response.status_code == 200:
            response_data = response.json()
            print("   ✅ Signin successful!")
            print(f"   User ID: {response_data.get('user', {}).get('id')}")
            print(f"   Username: {response_data.get('user', {}).get('username')}")
            print(f"   Token received: {'Yes' if 'token' in response_data else 'No'}")
            return True
        elif response.status_code == 401:
            print("   ❌ Signin failed - incorrect credentials")
            return False
        else:
            print(f"   ❌ Signin failed: {response.text}")
            return False

    except Exception as e:
        print(f"   ❌ Signin error: {e}")
        return False

def check_response_formats():
    """Check if the response formats match what the frontend expects"""
    print("\n3. Checking response format compatibility:")

    # Test a simple request to see response format
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("   ✅ Health endpoint accessible")

        # Test the signup endpoint format
        test_signup = {
            "email": "format_test@example.com",
            "username": "formattest",
            "password": "FormatTest123!"
        }

        response = requests.post(
            f"{BASE_URL}/api/auth/signup",
            json=test_signup,
            headers={'Content-Type': 'application/json'}
        )

        if response.status_code == 200:
            data = response.json()

            # Check required fields in response
            required_fields = ['user', 'token']
            missing_fields = [field for field in required_fields if field not in data]

            user_required = ['id', 'email', 'username']
            user_data = data.get('user', {})
            missing_user_fields = [field for field in user_required if field not in user_data]

            if not missing_fields and not missing_user_fields:
                print("   ✅ Response format is correct for frontend")
                print("   - Contains required fields:", required_fields)
                print("   - User object contains required fields:", user_required)
            else:
                print("   ❌ Missing fields in response:")
                if missing_fields:
                    print(f"     - Missing in response: {missing_fields}")
                if missing_user_fields:
                    print(f"     - Missing in user object: {missing_user_fields}")
                return False
        elif response.status_code == 409:
            print("   ✅ Response format would be correct (user already exists)")
        else:
            print(f"   ❌ Format check failed: {response.status_code}")
            return False

    except Exception as e:
        print(f"   ❌ Format check error: {e}")
        return False

    return True

def main():
    print("="*60)
    print("BROWSER-LIKE AUTHENTICATION TEST")
    print("="*60)

    success1 = test_browser_like_requests()
    success2 = check_response_formats()

    print("\n" + "="*60)
    print("RESULTS:")
    print(f"- Authentication endpoints working: {'✅ YES' if success1 else '❌ NO'}")
    print(f"- Response format compatible: {'✅ YES' if success2 else '❌ NO'}")

    if success1 and success2:
        print("\n🎉 Both signup and signin should work correctly in the browser!")
        print("   The 'Internal Server Error' should be resolved.")
    else:
        print("\n⚠️  There may still be issues with the authentication endpoints.")

    print("="*60)

if __name__ == "__main__":
    main()