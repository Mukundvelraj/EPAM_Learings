import pytest
import requests
from openpyxl import load_workbook
import json
import os

path = "FILE_NAME"
print("File exists : " ,os.path.exists(path))


def user_data():
    auth = "Bearer 1d4f6a63667a0e76ef5ab92a738f59d338d49fecba05471e35546f54465d0b2e"
    headers = { "Authorization": auth }
    url = "https://gorest.co.in/public/v2/users"

    wb = load_workbook("FILE_NAME")
    sheet = wb.active
    data = []
    for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,values_only=True):
        Name,Email,Gender,Status = row
        data.append(row)
    return data
        

@pytest.mark.parametrize("Name,Email,Gender,Status",user_data())
def test_api(Name,Email,Gender,Status):
        auth = "Bearer 1d4f6a63667a0e76ef5ab92a738f59d338d49fecba05471e35546f54465d0b2e"
        headers = { "Authorization": auth }
        url = "https://gorest.co.in/public/v2/users"
        a_data = {
            "name" : Name,
            "email" : Email,
            "gender" : Gender,
            "status" : Status
        }
        response = requests.post(url,json=a_data,headers=headers)
        print(f"User: {Name} - Status Code: {response.status_code} - Response: {json.dumps(response.json(), indent=4)}\n")
        assert response.status_code == 201, f"Failed to create user: {Name}"   
