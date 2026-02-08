import requests
import json

# Debug the exact request format that's causing the 400 Bad Request error

BASE_URL = "http://localhost:8000"

def debug_request_format():
    """Debug what's causing the 400 Bad Request error"""

    print("Debugging the 400 Bad Request error...")

    # Test with various request formats to see which one works

    # Format 1: What the frontend likely sends
    print("\n1. Testing typical frontend request format:")
    headers1 = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Origin': 'http://localhost:3003',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }

    data1 = {
        "email": "debug_test@example.com",
        "username": "debugtest",
        "password": "DebugTest123!"
    }

    try:
        response1 = requests.post(
            f"{BASE_URL}/api/auth/signup",
            json=data1,
            headers=headers1
        )

        print(f"   Status: {response1.status_code}")
        print(f"   Response: {response1.text}")

        if response1.status_code == 400:
            try:
                error_detail = response1.json()
                print(f"   Error details: {error_detail}")
            except:
                print("   Could not parse error details as JSON")

    except Exception as e:
        print(f"   Error: {e}")

    # Format 2: Check if backend expects different field names
    print("\n2. Testing if backend expects different field names:")

    # Let's check what our temporary backend expects in the function signature
    # From our temp_backend.py, it expects: user_create['email'], user_create['username'], user_create['password']
    # So the format should be correct

    # Let's try a simple request to see if there are validation issues
    print("\n3. Testing with minimal validation requirements:")
    data3 = {
        "email": "a@b.co",
        "username": "ab",
        "password": "Abc123!@"
    }

    try:
        response3 = requests.post(
            f"{BASE_URL}/api/auth/signup",
            json=data3,
            headers=headers1
        )

        print(f"   Status: {response3.status_code}")
        print(f"   Response: {response3.text}")

        if response3.status_code == 400:
            try:
                error_detail = response3.json()
                print(f"   Error details: {error_detail}")
            except:
                print("   Could not parse error details as JSON")

    except Exception as e:
        print(f"   Error: {e}")

    # Format 4: Test with exactly what should pass validation
    print("\n4. Testing with validated format:")
    data4 = {
        "email": "valid@example.com",
        "username": "validuser123",
        "password": "ValidPass123!"
    }

    try:
        response4 = requests.post(
            f"{BASE_URL}/api/auth/signup",
            json=data4,
            headers=headers1
        )

        print(f"   Status: {response4.status_code}")
        print(f"   Response: {response4.text}")

        if response4.status_code == 400:
            try:
                error_detail = response4.json()
                print(f"   Error details: {error_detail}")
            except:
                print("   Could not parse error details as JSON")
        elif response4.status_code == 200:
            print("   Success! This format works correctly.")
        elif response4.status_code == 409:  # User already exists
            print("   Success! User already exists (expected if running multiple times).")

    except Exception as e:
        print(f"   Error: {e}")

if __name__ == "__main__":
    debug_request_format()