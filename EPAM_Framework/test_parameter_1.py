import pytest 
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from openpyxl import load_workbook
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

wb = load_workbook("C:/Users/MukundVelraj/Desktop/Python/Python_Drive/Python Selenium/Python_Pytest/API_excel.xlsx")
sheet = wb.active
@pytest.fixture()
def browser():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.minimize_window()

def test_login_Id(browser):
    browser.get("https://www.saucedemo.com/v1/index.html")
    for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,values_only=True):
        username = row[0]
        password = row[1]
        try:
            wait = WebDriverWait(browser,10)
            name = wait.until(EC.element_to_be_clickable((By.ID,"user-name")))
            name.clear()
            name.send_keys(username)
            passw = wait.until(EC.element_to_be_clickable((By.ID,"password")))
            passw.clear()
            passw.send_keys(password)
            
            login_btn = wait.until(EC.element_to_be_clickable((By.ID,"login-button")))
            login_btn.click()
            assert  browser.title() == "Swag Labs"

            print(f"The {username} logged in successfully")

            wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "bm-burger-button"))).click()
            time.sleep(3)
            wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))).click()
            time.sleep(3)
            browser.get("https://www.saucedemo.com/v1/index.html")
        except Exception as e:
            print(f"The Exeception error is {e}")





