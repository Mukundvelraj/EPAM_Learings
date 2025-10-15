import requests
import pytest
import random

def test_post():
    base_url = "https://gorest.co.in"
    endpoint = "/public/v2/users"
    url = base_url + endpoint
    headers = { "Authorization": "Bearer 2a677f72aa507813e5a977c81284d42ea214cabff11187af3a7a5a06012b7836"}
    random_number = random.randint(1000, 9999)   # This is for random number 
    actual_data = {
        "name": "Mukund",
        "gender": "male",
        "email": f"mukund{random_number}@example.com",
        "status": "active"
    }
    response = requests.post(url,headers=headers,json=actual_data)
    print(f"Json data - {response.json()}")
    print(f"Status code - {response.status_code}")
    json_data = response.json()
    assert response.status_code == 201
    assert json_data["name"] == "Mukund"