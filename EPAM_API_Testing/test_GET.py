import httpx
import requests
import pytest

api_check = None
""" USING FIXTURES 

@pytest.fixture
def api_check():
    base_url = "https://reqres.in/"
    endpoint = "/api/users?page=2"
    url = base_url + endpoint
    yield url

def test_check(api_check):
    response = requests.get(api_check)
    print(f"The Json Data : {response.json()}")
    assert response.status_code == 200"""


# Using Paramterize Concept
@pytest.mark.parametrize("url",["https://reqres.in/api/users?page=2","https://reqres.in/api/users/2"])
def test_check(url):
    response = requests.get(url)
    print(f"The Json Data : {response.json()}")
    print(f"The Status Code : {response.status_code}")
    json_data = response.json()
    assert json_data["data"]["id"] == 2


    
