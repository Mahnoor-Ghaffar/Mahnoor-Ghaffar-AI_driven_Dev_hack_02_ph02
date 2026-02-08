import requests

# Debug the exact request format being sent

def debug_request_format():
    print("Debugging request format...")

    backend_url = "http://localhost:8000"

    # Test with different variations of what the frontend might be sending
    headers = {
        'Content-Type': 'application/json',
        'Origin': 'http://localhost:3004',
    }

    test_cases = [
        {
            "name": "Standard format",
            "data": {"email": "test@example.com", "username": "testuser", "password": "TestPass123!"}
        },
        {
            "name": "With extra fields",
            "data": {"email": "test@example.com", "username": "testuser", "password": "TestPass123!", "confirmPassword": "TestPass123!"}
        },
        {
            "name": "Min requirements",
            "data": {"email": "a@b.co", "username": "abc", "password": "Abc123!@"}
        },
        {
            "name": "Max username length",
            "data": {"email": "test@example.com", "username": "a" * 30, "password": "TestPass123!"}
        },
        {
            "name": "Common format from browser",
            "data": {"email": "demo@example.com", "username": "demouser", "password": "DemoPass123!"}
        }
    ]

    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{i}. Testing: {test_case['name']}")
        print(f"   Data: {test_case['data']}")

        try:
            response = requests.post(
                f"{backend_url}/api/auth/signup",
                json=test_case['data'],
                headers=headers
            )

            print(f"   Status: {response.status_code}")

            if response.status_code == 400:
                try:
                    error_detail = response.json()
                    print(f"   Error: {error_detail}")
                except:
                    print(f"   Raw error: {response.text}")
            elif response.status_code == 200:
                print("   SUCCESS: Valid data accepted")
            elif response.status_code == 409:
                print("   SUCCESS: Data valid, user already exists")

        except Exception as e:
            print(f"   Exception: {e}")

    # Test what happens with invalid data to see exact error messages
    print(f"\n{i+1}. Testing with intentionally invalid data:")

    invalid_cases = [
        {
            "name": "Short username",
            "data": {"email": "test@example.com", "username": "ab", "password": "TestPass123!"}
        },
        {
            "name": "Long username",
            "data": {"email": "test@example.com", "username": "a" * 31, "password": "TestPass123!"}
        },
        {
            "name": "Weak password",
            "data": {"email": "test@example.com", "username": "testuser", "password": "weak"}
        },
        {
            "name": "Invalid email",
            "data": {"email": "invalid-email", "username": "testuser", "password": "TestPass123!"}
        }
    ]

    for j, invalid_case in enumerate(invalid_cases, i+2):
        print(f"\n{j}. Testing: {invalid_case['name']}")
        print(f"   Data: {invalid_case['data']}")

        try:
            response = requests.post(
                f"{backend_url}/api/auth/signup",
                json=invalid_case['data'],
                headers=headers
            )

            print(f"   Status: {response.status_code}")
            if response.status_code == 400:
                try:
                    error_detail = response.json()
                    print(f"   Expected error: {error_detail}")
                except:
                    print(f"   Raw error: {response.text}")
        except Exception as e:
            print(f"   Exception: {e}")

if __name__ == "__main__":
    debug_request_format()