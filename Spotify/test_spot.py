import pytest
import base64
import requests
import json
import os

# Spotify App Credentials
client_id = "ff28fbd15ce34e3c89a9862bb182c494"
client_secret = "733daa8fea9b49ddad8f4a26f4fa94b5"
redirect_url = "https://127.0.0.1:9090/callback"


# Get refresh token

def get_new_access_token(refresh_token: str) -> str:
    auth_str = f"{client_id}:{client_secret}"
    base = base64.b64encode(auth_str.encode()).decode()

    headers = {
        "Authorization": f"Basic {base}",
        "Content-Type": "application/x-www-form-urlencoded"
    }
    data = {
        "grant_type": "refresh_token",
        "refresh_token": refresh_token
    }
    response = requests.post("https://accounts.spotify.com/api/token", headers=headers, data=data)
    response.raise_for_status()
    tokens = response.json()
    return tokens["access_token"]


# Pytest Fixture: Tokens
@pytest.fixture(scope="session")
def token():
    """
    Fixture to provide fresh access token & saved refresh token.
    You must run authorization code flow ONCE to get refresh_token.txt
    """

    refresh_file = "refresh_token.txt"

    # Step 1. Ensure we already have a refresh token stored
    if not os.path.exists(refresh_file):
        raise RuntimeError(
            "No refresh_token.txt found. Run the auth flow once to generate it!"
        )

    with open(refresh_file, "r") as f:
        refresh_token = f.read().strip()

    # Step 2. Get new access token using refresh token
    access_token = get_new_access_token(refresh_token)

    return {
        "access_token": access_token,
        "refresh_token": refresh_token
    }

# -------------------------------
# Test: Create Playlist
# -------------------------------
def test_create(token):
    header = {
        "Authorization": f"Bearer {token['access_token']}",
        "Content-Type": "application/json"
    }

    # Step 1. Get user profile
    response = requests.get("https://api.spotify.com/v1/me", headers=header)
    if response.status_code != 200:
        pytest.fail(f"Auth failed: {response.status_code} {response.text}")

    user_id = response.json().get("id")
    print("User ID:", user_id)

    # Step 2. Create playlist
    playlist_url = f"https://api.spotify.com/v1/users/{user_id}/playlists"
    payload = {
        "name": "My_Pytest_Playlist",
        "description": "Created with Python + Pytest",
        "public": False
    }
    response = requests.post(playlist_url, headers=header, json=payload)
    print("Playlist creation response:", response.status_code, response.text)

    response.raise_for_status()
    response_result = response.json()

    assert response_result.get("name") == "My_Pytest_Playlist"
    print(json.dumps(response_result, indent=2))
