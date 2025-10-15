import requests
import json
url = "https://gorest.co.in/"
response = requests.get(f"{url}/public/v2/users/7440182")
assert response.status_code == 200
json_file = response.json()
print(json_file)