from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
import requests

url = "https://the-internet.herokuapp.com/basic_auth"
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://the-internet.herokuapp.com/")
time.sleep(3)
driver.maximize_window()
driver.find_element(By.XPATH,'//a[normalize-space()="Basic Auth"]').click
time.sleep(3)

# Tradational way of authentication 
#driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")
#time.sleep(3)

# Modern Way of Authntication
username = "admin"
password =  "admin"

response = requests.get(url, auth=(username,password))
if response.status_code >= 200:
    print("Authenticatio Passed")
    print(f"Authentication passed code : {response.status_code} ")
else:
    print(f"Authencation code : {response.status_code}")
print("Enter the button...to close me")
input()
driver.quit()
