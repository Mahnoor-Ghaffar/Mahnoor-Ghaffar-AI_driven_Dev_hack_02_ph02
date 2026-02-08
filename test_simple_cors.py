import requests
import json

# Test CORS and API accessibility

BASE_URL = "http://localhost:8000"

def test_cors_and_accessibility():
    """Test if the API is accessible from the frontend with proper CORS headers"""

    print("Testing API accessibility and CORS configuration...")
    print(f"Target URL: {BASE_URL}/api/auth/signup")

    # Test with appropriate headers that mimic browser requests
    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Origin': 'http://localhost:3003',  # Frontend origin
        'Referer': 'http://localhost:3003/',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }

    test_data = {
        "email": "cors_test@example.com",
        "username": "corstest",
        "password": "CorsTest123!"
    }

    try:
        # First test OPTIONS preflight request
        print("\n1. Testing OPTIONS preflight request...")
        options_response = requests.options(
            f"{BASE_URL}/api/auth/signup",
            headers={
                'Access-Control-Request-Method': 'POST',
                'Access-Control-Request-Headers': 'Content-Type',
                'Origin': 'http://localhost:3003'
            }
        )

        print(f"   OPTIONS status: {options_response.status_code}")

        if options_response.status_code in [200, 204]:
            print("   SUCCESS: Preflight request successful")

            # Now test the actual POST request
            print("\n2. Testing actual POST request...")
            response = requests.post(
                f"{BASE_URL}/api/auth/signup",
                json=test_data,
                headers=headers
            )

            print(f"   POST status: {response.status_code}")

            if response.status_code in [200, 409]:  # 409 means user exists, which is OK
                print("   SUCCESS: POST request successful")

                # Check CORS headers in response
                cors_headers = {k.lower(): v for k, v in response.headers.items()}
                has_cors_origin = 'access-control-allow-origin' in cors_headers
                cors_origin_value = cors_headers.get('access-control-allow-origin', '')

                print(f"   CORS Allow Origin: {cors_origin_value}")

                if has_cors_origin and (cors_origin_value == '*' or 'localhost:3003' in cors_origin_value or cors_origin_value == 'http://localhost:3003'):
                    print("   SUCCESS: CORS headers are properly configured")
                    return True
                else:
                    print("   ERROR: CORS headers are not properly configured")
                    return False
            else:
                print(f"   ERROR: POST request failed: {response.text}")
                return False
        else:
            print(f"   ERROR: Preflight request failed: {options_response.status_code}")
            return False

    except requests.exceptions.ConnectionError:
        print("   ERROR: Cannot connect to backend server")
        return False
    except requests.exceptions.RequestException as e:
        print(f"   ERROR: Request failed: {e}")
        return False

if __name__ == "__main__":
    success = test_cors_and_accessibility()
    if success:
        print("\nAPI is accessible with proper CORS configuration!")
        print("The 'Failed to fetch' error should now be resolved.")
    else:
        print("\nThere are still issues with API accessibility or CORS configuration.")