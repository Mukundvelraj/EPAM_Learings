import pytest
import urllib
import requests
import base64

client_id = "ff28fbd15ce34e3c89a9862bb182c494"
client_secret = "733daa8fea9b49ddad8f4a26f4fa94b5"
redirect_url = "https://127.0.0.1:9090/callback"
scope = "playlist-modify-public playlist-modify-private user-read-private"

class Auth:
    @staticmethod
    def get_url():
        url = (
            "https://accounts.spotify.com/authorize"
            f"?client_id={client_id}"
            "&response_type=code"
            f"&redirect_uri={urllib.parse.quote(redirect_url)}"
            f"&scope={urllib.parse.quote(scope)}"
        )
        print(url)
Auth.get_url()