import pytest
import requests
import json

def test_get_playlist_details(get_token):
    playlist_id = "3cEYpjA9oz9GiPac4AsH4n"
    url = f"https://api.spotify.com/v1/playlists/{playlist_id}"
    header = {
        "Authorization": f"Bearer {get_token}",
        "Content-Type": "application/json"
    }
    respo_playlist = requests.get(url,headers=header)
    assert respo_playlist.status_code == 200
    json_file_2 = respo_playlist.json()
    print(json_file_2)
