import pytest
import requests
from openpyxl import load_workbook
import json
import os

path = "File_Name"
print("File exists : " ,os.path.exists(path))

def excel_data():
    wb = load_workbook("File_Name")
    sheet = wb.active
    data = []
    for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,values_only=True):
        data.append(row)
    return data

@pytest.fixture()
def user_data(request):
      Name,Email,Gender,Status = request.param
      return {
            "name" : Name,
            "email" : Email,
            "gender" : Gender,
            "status" : Status
        }
@pytest.mark.parametrize("user_data",excel_data(),indirect=True)
def test_data(user_data):
        auth = "Bearer 1d4f6a63667a0e76ef5ab92a738f59d338d49fecba05471e35546f54465d0b2e"
        headers = { "Authorization": auth }
        url = "https://gorest.co.in/public/v2/users"
        response = requests.post(url,json=user_data,headers=headers)
        print(f"User: {user_data['name']} - Status Code: {response.status_code} - Response: {json.dumps(response.json(), indent=4)}\n")
        assert response.status_code == 201, f"Failed to create user: {user_data['name']}"   
