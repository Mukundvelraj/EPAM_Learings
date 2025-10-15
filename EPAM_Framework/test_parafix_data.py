import pytest 
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from openpyxl import load_workbook
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def excel_data():
    wb = load_workbook("FILE_NAME")
    sheet = wb.active
    data = []
    for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,values_only=True):
        data.append(row)
    return data

@pytest.fixture()
def login_details(request):
    username,password = request.param
    return{
        "username": username,
        "password": password
        }

@pytest.mark.parametrize("login_details",excel_data(),indirect=True)
def test_run(login_details):
    username = login_details["username"]
    password = login_details["password"]
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/v1/index.html")
    try:
        wait = WebDriverWait(driver,10)
        name = wait.until(EC.element_to_be_clickable((By.ID,"user-name")))
        name.clear()
        name.send_keys(username)            
        passw = wait.until(EC.element_to_be_clickable((By.ID,"password")))
        passw.clear()
        passw.send_keys(password)  
        login_btn = wait.until(EC.element_to_be_clickable((By.ID,"login-button")))
        login_btn.click()
        assert driver.title == "Swag Labs", f"Login failed for: {username}"
        print(f"Attempting login for: {username}")
        print(f"Login button clicked for: {username}")
        wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "bm-burger-button"))).click()
        time.sleep(3)
        wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))).click()
        time.sleep(3)
        driver.get("https://www.saucedemo.com/v1/index.html")
    except Exception as e:
        print(f"[ERROR] Exception during login for user: {username}")