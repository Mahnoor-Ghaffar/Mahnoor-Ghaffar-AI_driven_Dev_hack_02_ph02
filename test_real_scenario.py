import requests
import json

# Test the exact scenario from the browser

BASE_URL = "http://localhost:8000"

def test_real_scenario():
    """Test the exact scenario that's happening in the browser"""

    print("Testing real scenario from browser...")

    # Test the exact format the frontend sends with proper headers
    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Origin': 'http://localhost:3003',
        'Referer': 'http://localhost:3003/auth/sign-up',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    # Test the exact format that would be sent from the form
    # Based on the signup page, it collects email, username, password
    test_cases = [
        {
            "name": "Standard test case",
            "data": {
                "email": "realtest@example.com",
                "username": "realtestuser",
                "password": "RealTest123!"
            }
        },
        {
            "name": "Minimal valid case",
            "data": {
                "email": "a@test.com",
                "username": "abc",  # Exactly 3 chars (minimum)
                "password": "Abc123!@"
            }
        },
        {
            "name": "From browser form scenario",
            "data": {
                "email": "demo@example.com",
                "username": "demouser",
                "password": "DemoPass123!"
            }
        }
    ]

    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{i}. Testing: {test_case['name']}")
        print(f"   Data: {test_case['data']}")

        try:
            response = requests.post(
                f"{BASE_URL}/api/auth/signup",
                json=test_case['data'],
                headers=headers
            )

            print(f"   Status: {response.status_code}")

            if response.status_code == 200:
                print("   ✅ SUCCESS: Request processed successfully")
                response_data = response.json()
                print(f"   Response keys: {list(response_data.keys())}")
            elif response.status_code == 409:
                print("   ✅ SUCCESS: User already exists (expected for repeated tests)")
            elif response.status_code == 400:
                print("   ❌ FAILED: Bad Request")
                try:
                    error_detail = response.json()
                    print(f"   Error: {error_detail}")
                except:
                    print(f"   Raw response: {response.text}")
            else:
                print(f"   ❌ Unexpected status: {response.status_code}")
                print(f"   Response: {response.text}")

        except Exception as e:
            print(f"   ❌ Exception: {e}")

    # Also test with a raw request that mimics browser fetch exactly
    print(f"\n{i+1}. Testing raw request with exact fetch-like headers:")

    raw_headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'cache-control': 'no-cache',
        'content-type': 'application/json',
        'pragma': 'no-cache',
        'sec-ch-ua': '"Google Chrome";v="95", "Chromium";v="95", ";Not A Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'origin': 'http://localhost:3003',
        'referer': 'http://localhost:3003/',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/95.0.4638.69 Safari/537.36'
    }

    raw_data = {
        "email": "rawtest@example.com",
        "username": "rawtestuser",
        "password": "RawTest123!"
    }

    try:
        response = requests.post(
            f"{BASE_URL}/api/auth/signup",
            json=raw_data,
            headers=raw_headers
        )

        print(f"   Status: {response.status_code}")

        if response.status_code == 200:
            print("   ✅ SUCCESS: Raw request processed successfully")
        elif response.status_code == 409:
            print("   ✅ SUCCESS: User already exists")
        else:
            print(f"   ❌ Raw request failed: {response.status_code}")
            try:
                error_detail = response.json()
                print(f"   Error: {error_detail}")
            except:
                print(f"   Raw response: {response.text}")

    except Exception as e:
        print(f"   ❌ Raw request exception: {e}")

if __name__ == "__main__":
    test_real_scenario()