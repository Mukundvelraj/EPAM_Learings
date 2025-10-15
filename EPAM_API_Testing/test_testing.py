import pytest
import requests
import json
def test_api():
    base_url = "https://reqres.in"
    endpoint = "/api/users"
    url = base_url + endpoint
    response = requests.get(url)
    json_data = response.json()
    print(json.dumps(json_data,indent=5))
    assert json_data['page'] == 1