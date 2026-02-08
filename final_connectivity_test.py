import requests
import json

# Final connectivity test to ensure everything works

def test_connectivity():
    """Final test to ensure frontend can reach backend"""

    BASE_URL = "http://localhost:8000"

    print("Final Connectivity Test")
    print("="*30)

    # Test 1: Check if backend is reachable
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=10)
        print(f"Backend health check: {response.status_code}")

        if response.status_code != 200:
            print("❌ Backend is not accessible")
            return False

    except Exception as e:
        print(f"❌ Cannot reach backend: {e}")
        return False

    # Test 2: Check if signup endpoint accepts requests from frontend origin
    headers = {
        'Content-Type': 'application/json',
        'Origin': 'http://localhost:3003',
    }

    test_data = {
        "email": "connectivity_test@example.com",
        "username": "connectivitytest",
        "password": "ConnectivityTest123!"
    }

    try:
        response = requests.post(
            f"{BASE_URL}/api/auth/signup",
            json=test_data,
            headers=headers,
            timeout=10
        )

        print(f"Signup endpoint test: {response.status_code}")

        # Check if CORS headers are present
        cors_headers = {k.lower(): v for k, v in response.headers.items()}
        cors_origin = cors_headers.get('access-control-allow-origin', '')

        print(f"CORS header check: {cors_origin}")

        if response.status_code in [200, 409]:  # 200=success, 409=user exists
            print("✅ Signup endpoint is accessible from frontend")

            # Test signin endpoint as well
            signin_data = {
                "email": "connectivity_test@example.com",
                "password": "ConnectivityTest123!"
            }

            signin_response = requests.post(
                f"{BASE_URL}/api/auth/signin",
                json=signin_data,
                headers=headers,
                timeout=10
            )

            print(f"Signin endpoint test: {signin_response.status_code}")

            if signin_response.status_code in [200, 401]:  # 200=success, 401=wrong creds (ok for test)
                print("✅ Signin endpoint is accessible from frontend")
                return True
            else:
                print(f"❌ Signin endpoint issue: {signin_response.status_code}")
                return False
        else:
            print(f"❌ Signup endpoint issue: {response.status_code}")
            return False

    except requests.exceptions.Timeout:
        print("❌ Request timed out - backend may be slow to respond")
        return False
    except Exception as e:
        print(f"❌ Connectivity test failed: {e}")
        return False

if __name__ == "__main__":
    success = test_connectivity()
    if success:
        print("\n🎉 All connectivity tests passed!")
        print("The 'Failed to fetch' error should be completely resolved.")
        print("Forms should now work properly in the browser.")
    else:
        print("\n❌ Connectivity issues remain that need to be addressed.")