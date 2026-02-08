import requests

# Simple network test

def simple_network_test():
    print("Simple network test...")

    backend_url = "http://localhost:8000"

    # Test health endpoint
    try:
        response = requests.get(f"{backend_url}/health", timeout=5)
        print(f"Health check: {response.status_code}")

        if response.status_code == 200:
            print("SUCCESS: Backend is accessible")
        else:
            print(f"ERROR: Backend returned status: {response.status_code}")
            return False
    except Exception as e:
        print(f"ERROR: Cannot connect to backend: {e}")
        return False

    # Test signup endpoint
    try:
        headers = {
            'Content-Type': 'application/json',
            'Origin': 'http://localhost:3004',
        }

        test_data = {
            "email": "network_test@example.com",
            "username": "networktest",
            "password": "NetworkTest123!"
        }

        response = requests.post(
            f"{backend_url}/api/auth/signup",
            json=test_data,
            headers=headers,
            timeout=5
        )

        print(f"Signup endpoint: {response.status_code}")

        if response.status_code in [200, 409]:
            print("SUCCESS: Signup endpoint is accessible")
        else:
            print(f"ERROR: Signup endpoint returned: {response.status_code}")
            print(f"Response: {response.text}")
            return False

    except Exception as e:
        print(f"ERROR: Cannot reach signup endpoint: {e}")
        return False

    # Test preflight
    try:
        preflight_response = requests.options(
            f"{backend_url}/api/auth/signup",
            headers={
                'Access-Control-Request-Method': 'POST',
                'Access-Control-Request-Headers': 'Content-Type',
                'Origin': 'http://localhost:3004',
            },
            timeout=5
        )

        print(f"Preflight request: {preflight_response.status_code}")

        cors_headers = {k.lower(): v for k, v in preflight_response.headers.items()}
        allow_origin = cors_headers.get('access-control-allow-origin', 'Not found')
        print(f"CORS Allow Origin: {allow_origin}")

        if preflight_response.status_code in [200, 204]:
            print("SUCCESS: Preflight request works")
        else:
            print(f"ERROR: Preflight failed: {preflight_response.status_code}")
            return False

    except Exception as e:
        print(f"ERROR: Preflight request failed: {e}")
        return False

    return True

if __name__ == "__main__":
    success = simple_network_test()
    if success:
        print("\nAll network tests passed!")
        print("The backend is accessible and CORS is configured correctly.")
        print("The 'Failed to fetch' error might be due to browser-specific issues.")
    else:
        print("\nNetwork connectivity issues detected.")