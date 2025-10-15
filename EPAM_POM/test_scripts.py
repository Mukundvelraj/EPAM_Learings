from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from openpyxl import load_workbook
from login_page_POM import Loginpage 
import os

path = "File_NAme"
print("Exists?", os.path.exists(path))

wb = load_workbook("File_NAme")
sheet=wb.active
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
url = "https://www.saucedemo.com/v1"
driver.get(url)
driver.maximize_window()
for rows in sheet.iter_rows(min_row=2,max_row=sheet.max_row, values_only=True):
    username = rows[0]
    password = rows[1]
    
    login= Loginpage(driver)
    login.username(username)
    login.password(password)
    login.click_bt()
    login.logout()
driver.quit()