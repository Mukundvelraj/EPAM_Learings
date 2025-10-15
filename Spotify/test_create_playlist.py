import requests
import json
from test_token import get_new_access_token,token


def test_create(token):
    access_token = token['access_token']
    refresh_token = token['refresh_token']

    header = {"Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"}
    
    response = requests.get("https://api.spotify.com/v1/me", headers=header)

    if response.status_code == 401:
        access_token = get_new_access_token(refresh_token)
        header["Authorization"] = f"Bearer {access_token}"
        response = requests.get("https://api.spotify.com/v1/me", headers=header)

    user_id = response.json().get("id")
    print("User ID:", user_id)
    playlist_url = f"https://api.spotify.com/v1/users/{user_id}/playlists"
    payload = {
        "name": "My_Pytest_Playlist",
        "description": "Created with Python + Pytest",
        "public": False
    }
    response = requests.post(playlist_url, headers=header,json=payload)
    response.raise_for_status()
    response_result = response.json()
    assert response_result.get("name") == "My_Pytest_Playlist"
    print(json.dumps(response.json(),indent=2))


