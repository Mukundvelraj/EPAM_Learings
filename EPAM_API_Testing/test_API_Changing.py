import pytest
import requests
import random
import json

auth = "Bearer 1d4f6a63667a0e76ef5ab92a738f59d338d49fecba05471e35546f54465d0b2e"
headers = { "Authorization": auth }

@pytest.fixture(scope="module")
def user_id():
    url = "https://gorest.co.in/public/v2/users"
    random_number = random.randint(1000, 9999)
    data = {
        "name": "Mukund",
        "email": f"mukund{random_number}@example.com",
        "gender": "male",
        "status": "inactive"
    }
    response = requests.post(url, json=data, headers=headers)
    assert response.status_code == 201
    user_id = response.json()["id"]
    print(f"User Created: {user_id}")
    return user_id

def test_put(user_id):
    url = f"https://gorest.co.in/public/v2/users/{user_id}"
    updated_data = {
        "name": "Mukund Velraj",
        "email": f"velraj{random.randint(1000,9999)}@apple.com",
        "gender": "male",
        "status": "active"
    }
    response = requests.put(url, json=updated_data, headers=headers)
    json_data = response.json()
    print(f"PUT Response:\n{json.dumps(json_data, indent=4)}")
    assert response.status_code == 200
    assert json_data["status"] == "active"

def test_get(user_id):
    url = f"https://gorest.co.in/public/v2/users/{user_id}"
    response = requests.get(url, headers=headers)
    json_data = response.json()
    print(f"GET Response:\n{json.dumps(json_data, indent=4)}")
    assert response.status_code == 200
    assert "id" in json_data

def test_delete(user_id):
    url = f"https://gorest.co.in/public/v2/users/{user_id}"
    response = requests.delete(url, headers=headers)
    print(f"DELETE Status Code: {response.status_code}")
    print(f"DELETE Response Text: {response.text}")
    assert 200 <= response.status_code < 300