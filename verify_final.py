import requests
import json

# Final verification with exact configuration

def verify_configuration():
    """Verify the exact configuration that frontend will use"""

    print("Verifying final configuration...")

    # This matches what the frontend will use:
    # Base URL from env: http://localhost:8000
    # Endpoint from auth.ts: /api/auth/signup
    # Combined: http://localhost:8000/api/auth/signup

    base_url = "http://localhost:8000"
    endpoint = "/api/auth/signup"  # This comes from AUTH_ENDPOINTS in auth.ts
    full_url = f"{base_url}{endpoint}"

    print(f"Base URL: {base_url}")
    print(f"Endpoint: {endpoint}")
    print(f"Full URL: {full_url}")

    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Origin': 'http://localhost:3004'  # New frontend port
    }

    # Test data that definitely meets all validation requirements
    test_data = {
        "email": "finalverify@example.com",
        "username": "finalverify",  # 11 chars - within 3-30 limit
        "password": "FinalVerify123!"  # Meets all strength requirements
    }

    print(f"Sending data: {test_data}")

    try:
        response = requests.post(full_url, json=test_data, headers=headers)

        print(f"Response status: {response.status_code}")

        if response.status_code == 200:
            print("✅ SUCCESS: Request completed successfully")
            try:
                response_data = response.json()
                expected_fields = ['user', 'token', 'refresh_token', 'token_type', 'expires_at']

                missing_fields = [field for field in expected_fields if field not in response_data]

                if not missing_fields:
                    print("✅ SUCCESS: Response has all expected fields")
                    print(f"   User ID: {response_data['user']['id']}")
                    print(f"   Token received: {'Yes' if response_data['token'] else 'No'}")
                    return True
                else:
                    print(f"❌ ERROR: Missing fields in response: {missing_fields}")
                    return False

            except Exception as e:
                print(f"❌ ERROR: Could not parse response JSON: {e}")
                return False

        elif response.status_code == 409:
            print("✅ SUCCESS: Request would work, but user already exists")
            return True
        else:
            print(f"❌ ERROR: Request failed with status {response.status_code}")
            try:
                error_text = response.text
                print(f"   Response: {error_text}")
            except:
                print("   Could not read response")
            return False

    except Exception as e:
        print(f"❌ ERROR: Request failed with exception: {e}")
        return False

if __name__ == "__main__":
    success = verify_configuration()
    if success:
        print("\n🎉 Configuration is correct!")
        print("The frontend should now be able to reach the backend successfully.")
        print("Try the forms in your browser at http://localhost:3004")
    else:
        print("\n❌ There are still configuration issues to resolve.")