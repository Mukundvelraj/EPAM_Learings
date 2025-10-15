from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pytest
from openpyxl import load_workbook

wb = load_workbook("File_name")
sheet = wb.active

@pytest.fixture
def browser():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.minimize_window()

def test_login(browser):
    browser.get("https://www.saucedemo.com/v1/index.html")
    wb = load_workbook("File_name")
    sheet = wb.active
    for rows in sheet.iter_rows(min_row=2,max_row=sheet.max_row,values_only=True):
        username = rows[0]
        password = rows[1]
        wait=WebDriverWait(browser,timeout=10)
        wait.until(EC.presence_of_element_located((By.ID, "user-name"))).clear()
        wait.until(EC.presence_of_element_located((By.ID,"user-name"))).send_keys(username)
        wait.until(EC.presence_of_element_located((By.ID, "password"))).clear()
        wait.until(EC.presence_of_element_located((By.ID,"password"))).send_keys(password)
        browser.find_element(By.ID, "login-button").click()
        wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "bm-burger-button"))).click()
        wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))).click()
        assert username is not None, "Username should not be empty"
        assert password == "secret_sauce", f"Password does not match for {username}"
    print("Finally Complted the FIXTURES SWAG LOGIN")


