import pytest
import base64
import requests
import json
from test_auth_url import client_id,client_secret,redirect_url

code = "AQB99UKqKtz_I-vpcPzHJfBl-8YL-dhMnx0pXL1xh_vlvQTCBpTrD7EnCcIg5hmTUDax_-YWlVgG54x-akg7bnJBsDC6oE_1zpCkOth_ltZ4w5JbC7n8NxTW2L53MEdXN115MR3XoxUq7TvtToYqafHnMdfKN_KhvYgVecy0HqeolHns0XeTkEp_Z1w9scZ5nU0a4hj6vISDIvfSnYIY1SnkVOELMuEIPldsrkDF9CzR1l-dPPMEZ9HVfuMaKJx--SjFxLsOyQ"
@pytest.fixture(scope='session')
def token():
        auth = f"{client_id}:{client_secret}"
        base = base64.b64encode(auth.encode()).decode()

        header= {
        "Authorization": f"Basic {base}",
        "Content-Type":
         "application/x-www-form-urlencoded"
        }
        data_json = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": redirect_url
        }
        response = requests.post("https://accounts.spotify.com/api/token",headers=header, data=data_json)
        tokens = response.json()
        print(f"The Refresh token : {tokens.get('refresh_token')}")
        print(f"The Refresh token : {tokens.get('access_token')}")
        return {
                "access_token": f"{tokens.get('access_token')}",
                "refresh_token":f"{tokens.get('refresh_token')}"}

def get_new_access_token(refresh_token):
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
    return response.json().get("access_token")

