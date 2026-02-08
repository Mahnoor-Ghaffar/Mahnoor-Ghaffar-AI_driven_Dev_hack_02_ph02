import requests
import socket

# Test network connectivity between frontend and backend

def test_network_connectivity():
    """Test network connectivity between frontend and backend"""

    print("Testing network connectivity...")

    # Test if the backend server is actually reachable
    backend_url = "http://localhost:8000"

    print(f"Testing backend accessibility at {backend_url}")

    try:
        # Test basic connectivity
        response = requests.get(f"{backend_url}/health", timeout=5)
        print(f"Health check: {response.status_code}")

        if response.status_code == 200:
            print("✅ Backend is accessible")
        else:
            print(f"❌ Backend returned status: {response.status_code}")

    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend - connection refused")
        return False
    except requests.exceptions.Timeout:
        print("❌ Connection to backend timed out")
        return False
    except Exception as e:
        print(f"❌ Error connecting to backend: {e}")
        return False

    # Test if the specific endpoints are accessible
    print("\nTesting specific endpoints:")

    # Test signup endpoint
    try:
        headers = {
            'Content-Type': 'application/json',
            'Origin': 'http://localhost:3004',  # Current frontend port
            'User-Agent': 'Mozilla/5.0 (compatible; browser-test)'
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

        if response.status_code in [200, 409]:  # 200=success, 409=user exists
            print("✅ Signup endpoint is accessible")
        else:
            print(f"❌ Signup endpoint returned: {response.status_code}")
            print(f"Response: {response.text}")

    except Exception as e:
        print(f"❌ Error testing signup endpoint: {e}")
        return False

    # Test if we can reach the backend from the perspective of the frontend port
    print(f"\nTesting from frontend perspective (origin: http://localhost:3004)")

    # Test preflight request
    try:
        preflight_response = requests.options(
            f"{backend_url}/api/auth/signup",
            headers={
                'Access-Control-Request-Method': 'POST',
                'Access-Control-Request-Headers': 'Content-Type',
                'Origin': 'http://localhost:3004',
                'User-Agent': 'Mozilla/5.0 (compatible; browser-test)'
            },
            timeout=5
        )

        print(f"Preflight (OPTIONS) request: {preflight_response.status_code}")

        # Check CORS headers
        cors_headers = {k.lower(): v for k, v in preflight_response.headers.items()}
        allow_origin = cors_headers.get('access-control-allow-origin', 'Not found')
        allow_methods = cors_headers.get('access-control-allow-methods', 'Not found')

        print(f"Access-Control-Allow-Origin: {allow_origin}")
        print(f"Access-Control-Allow-Methods: {allow_methods}")

        if preflight_response.status_code in [200, 204]:
            print("✅ Preflight request successful")
        else:
            print("❌ Preflight request failed")

    except Exception as e:
        print(f"❌ Error testing preflight: {e}")
        return False

    return True

if __name__ == "__main__":
    success = test_network_connectivity()
    if success:
        print("\n✅ Network connectivity is working correctly!")
        print("The 'Failed to fetch' error might be due to other factors.")
    else:
        print("\n❌ Network connectivity issues detected!")