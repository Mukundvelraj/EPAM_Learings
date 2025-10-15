import pytest
import requests
import base64

@pytest.fixture
def get_token():
    client_id = "ff28fbd15ce34e3c89a9862bb182c494"
    client_secret = "733daa8fea9b49ddad8f4a26f4fa94b5"

    auth = f"{client_id}:{client_secret}"
    base = base64.b64encode(auth.encode()).decode()

    header = {"Authorization":f"Basic {base}",
            "Content-Type":"application/x-www-form-urlencoded"
            }

    data = {
        "grant_type" : "client_credentials"
    }

    response = requests.post("https://accounts.spotify.com/api/token", headers=header, data=data)
    token = response.json()
    print("Response status:", response.status_code)
    print("Response body:", response.text)
    if response.status_code == 200:
        return response.json()['access_token']
    else:
        raise Exception("Failed to get access token")
