import requests
import json

BASE_URL = "http://localhost:8000"

def test_api():
    print("Testing the Todo API functionality...")

    # Test 1: Health check
    print("\n1. Testing health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Health check: {response.status_code} - {response.json()}")

    # Test 2: API root
    print("\n2. Testing root endpoint...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Root endpoint: {response.status_code} - {response.json()}")

    # Test 3: Register a new user
    print("\n3. Testing user registration...")
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "TestPass123!"  # Short, strong password that meets requirements
    }
    response = requests.post(f"{BASE_URL}/api/auth/signup", json=user_data)
    print(f"User registration: {response.status_code}")
    if response.status_code == 201:
        print("User registered successfully!")
    else:
        print(f"Registration failed: {response.text}")

    # Test 4: Login with the user
    print("\n4. Testing user login...")
    login_params = {
        "email": "test@example.com",
        "password": "TestPass123!"
    }
    response = requests.post(f"{BASE_URL}/api/auth/login", params=login_params)
    print(f"Login attempt: {response.status_code}")
    if response.status_code == 200:
        auth_response = response.json()
        token = auth_response.get('access_token')
        print("Login successful! Got token.")
    else:
        print(f"Login failed: {response.text}")
        return

    # Test 5: Create a task using the token
    print("\n5. Testing task creation...")
    headers = {"Authorization": f"Bearer {token}"}
    task_data = {
        "title": "Test Task",
        "description": "This is a test task created via API",
        "completed": False
    }
    response = requests.post(f"{BASE_URL}/api/tasks", json=task_data, headers=headers)
    print(f"Task creation: {response.status_code}")
    if response.status_code == 201:
        task = response.json()
        task_id = task['id']
        print(f"Task created successfully! ID: {task_id}")
    else:
        print(f"Task creation failed: {response.text}")
        return

    # Test 6: Get all tasks
    print("\n6. Testing task retrieval...")
    response = requests.get(f"{BASE_URL}/api/tasks", headers=headers)
    print(f"Get tasks: {response.status_code}")
    if response.status_code == 200:
        tasks = response.json()
        print(f"Retrieved {len(tasks)} tasks")
        for task in tasks:
            print(f"  - {task['title']} (ID: {task['id']})")
    else:
        print(f"Get tasks failed: {response.text}")

    # Test 7: Update the task
    print("\n7. Testing task update...")
    update_data = {
        "title": "Updated Test Task",
        "completed": True
    }
    response = requests.put(f"{BASE_URL}/api/tasks/{task_id}", json=update_data, headers=headers)
    print(f"Task update: {response.status_code}")
    if response.status_code == 200:
        updated_task = response.json()
        print(f"Task updated successfully! Title: {updated_task['title']}, Completed: {updated_task['completed']}")
    else:
        print(f"Task update failed: {response.text}")

    # Test 8: Toggle task status
    print("\n8. Testing task toggle...")
    response = requests.patch(f"{BASE_URL}/api/tasks/{task_id}/toggle", headers=headers)
    print(f"Task toggle: {response.status_code}")
    if response.status_code == 200:
        toggled_task = response.json()
        print(f"Task toggled! Completed: {toggled_task['completed']}")
    else:
        print(f"Task toggle failed: {response.text}")

    # Test 9: Delete the task
    print("\n9. Testing task deletion...")
    response = requests.delete(f"{BASE_URL}/api/tasks/{task_id}", headers=headers)
    print(f"Task deletion: {response.status_code}")
    if response.status_code == 204:
        print("Task deleted successfully!")
    else:
        print(f"Task deletion failed: {response.text}")

    print("\nAll API tests completed!")

if __name__ == "__main__":
    test_api()