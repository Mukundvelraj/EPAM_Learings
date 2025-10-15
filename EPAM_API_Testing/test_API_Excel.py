import pytest
import requests
from openpyxl import load_workbook
import json
import os

path = "FILE_NAME"
print("Exists?", os.path.exists(path))

def test_file():
    auth = "Bearer 1d4f6a63667a0e76ef5ab92a738f59d338d49fecba05471e35546f54465d0b2e"
    headers = { "Authorization": auth }
    url = "https://gorest.co.in/public/v2/users"
    
    wb = load_workbook("FILE_NAME")
    sheet = wb.active
    for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,values_only=True):
        Name,Email,Gender,Status = row
        payload = {
            "name" : Name,
            "email" : Email,
            "gender" : Gender,
            "status" : Status 
            }
        response = requests.post(url,json=payload,headers=headers)
        print(f"User: {Name} - Status Code: {response.status_code} - Response: {json.dumps(response.json(), indent=4)}\n")
        assert response.status_code == 201, f"Failed to create user: {Name}"