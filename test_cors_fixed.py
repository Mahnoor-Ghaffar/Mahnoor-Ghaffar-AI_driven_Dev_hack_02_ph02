import requests

# Test CORS after fixing the configuration

def test_cors_after_fix():
    print("Testing CORS after fixing configuration...")

    backend_url = "http://localhost:8000"

    # Test preflight request with the current frontend origin
    try:
        print(f"Testing preflight request to {backend_url}/api/auth/signup")

        preflight_response = requests.options(
            f"{backend_url}/api/auth/signup",
            headers={
                'Access-Control-Request-Method': 'POST',
                'Access-Control-Request-Headers': 'Content-Type',
                'Origin': 'http://localhost:3004',  # Current frontend port
            },
            timeout=5
        )

        print(f"Preflight request status: {preflight_response.status_code}")

        # Check CORS headers
        cors_headers = {k.lower(): v for k, v in preflight_response.headers.items()}
        allow_origin = cors_headers.get('access-control-allow-origin', 'Not found')
        allow_methods = cors_headers.get('access-control-allow-methods', 'Not found')
        allow_headers = cors_headers.get('access-control-allow-headers', 'Not found')

        print(f"Access-Control-Allow-Origin: {allow_origin}")
        print(f"Access-Control-Allow-Methods: {allow_methods}")
        print(f"Access-Control-Allow-Headers: {allow_headers}")

        if preflight_response.status_code in [200, 204]:
            print("SUCCESS: Preflight request is now working!")

            # Also test the actual POST request
            print("\nTesting actual POST request...")
            headers = {
                'Content-Type': 'application/json',
                'Origin': 'http://localhost:3004',
            }

            test_data = {
                "email": "cors_test@example.com",
                "username": "corstest",
                "password": "CorsTest123!"
            }

            response = requests.post(
                f"{backend_url}/api/auth/signup",
                json=test_data,
                headers=headers,
                timeout=5
            )

            print(f"POST request status: {response.status_code}")

            if response.status_code in [200, 409]:
                print("SUCCESS: POST request is also working!")
                return True
            else:
                print(f"ERROR: POST request failed: {response.status_code}")
                return False
        else:
            print(f"ERROR: Preflight request still failing: {preflight_response.status_code}")
            return False

    except Exception as e:
        print(f"ERROR: Preflight request failed with exception: {e}")
        return False

if __name__ == "__main__":
    success = test_cors_after_fix()
    if success:
        print("\n🎉 CORS is now properly configured!")
        print("The 'Failed to fetch' error should be resolved.")
    else:
        print("\nCORS issues still exist.")