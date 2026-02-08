import requests
import json

# Simple test to verify everything is working

BASE_URL = "http://localhost:8000"

def simple_test():
    print("Simple final test to verify functionality...")

    headers = {
        'Content-Type': 'application/json',
        'Origin': 'http://localhost:3003'
    }

    # Test signup
    signup_data = {
        "email": "finaltest@example.com",
        "username": "finaltestuser",
        "password": "FinalTest123!"
    }

    print("Testing signup endpoint...")
    response = requests.post(
        f"{BASE_URL}/api/auth/signup",
        json=signup_data,
        headers=headers
    )

    print(f"Signup status: {response.status_code}")

    if response.status_code == 200:
        print("SUCCESS: Signup endpoint works")
        response_data = response.json()
        print(f"Response keys: {list(response_data.keys())}")

        # Test signin with the same credentials
        signin_data = {
            "email": "finaltest@example.com",
            "password": "FinalTest123!"
        }

        print("Testing signin endpoint...")
        signin_response = requests.post(
            f"{BASE_URL}/api/auth/signin",
            json=signin_data,
            headers=headers
        )

        print(f"Signin status: {signin_response.status_code}")

        if signin_response.status_code == 200:
            print("SUCCESS: Signin endpoint works")
            return True
        else:
            print(f"ERROR: Signin failed with status {signin_response.status_code}")
            return False

    elif response.status_code == 409:
        print("SUCCESS: Signup works (user already exists)")

        # Test signin with the existing credentials
        signin_data = {
            "email": "finaltest@example.com",
            "password": "FinalTest123!"
        }

        print("Testing signin endpoint...")
        signin_response = requests.post(
            f"{BASE_URL}/api/auth/signin",
            json=signin_data,
            headers=headers
        )

        print(f"Signin status: {signin_response.status_code}")

        if signin_response.status_code == 200:
            print("SUCCESS: Signin endpoint works")
            return True
        else:
            print(f"ERROR: Signin failed with status {signin_response.status_code}")
            return False
    else:
        print(f"ERROR: Signup failed with status {response.status_code}")
        print(f"Response: {response.text}")
        return False

if __name__ == "__main__":
    success = simple_test()
    if success:
        print("\nAll endpoints are working correctly!")
        print("The forms should now work in the browser without 400 errors.")
    else:
        print("\nThere are still issues with the endpoints.")