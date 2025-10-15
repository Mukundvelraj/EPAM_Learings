import pytest
import requests
import json

def test_get_public_playlist(get_token):
    url = "https://api.spotify.com/v1/search?q=Arijith%20Singh&type=artist"
    authen = f"Bearer {get_token}"
    header = {"Authorization":f"{authen}",
               "Content-type":"application/json"}
    response_user = requests.get(url,headers=header)
    assert response_user.status_code == 200
    json_file = response_user.json()
    pretty_json_str = json.dumps(json_file, indent=4)
    print(pretty_json_str)
    artist_list = json_file['artists']['items']
    for artist in artist_list: 
        print(f"The Artist name : {artist['name']}")
        print(f"The {artist['name']}'s genre : {artist['genres']}")
        print(f"The {artist['name']} no of followers : {artist['followers']['total']}")
        print(f"The {artist['name']} id : {artist['id']}")
        print("-" * 50)
    