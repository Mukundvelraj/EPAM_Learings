from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.w3schools.com/html/html_forms.asp")
driver.maximize_window()

# Example (custom test site or your own)
driver.get("https://testautomationpractice.blogspot.com/")

# Locate checkbox
checkbox = driver.find_element(By.ID, "sunday")

# Select checkbox if not already selected
if not checkbox.is_selected():
    checkbox.click()
    print("Checkbox selected successfully")
else:
    checkbox.click()
    print(f"The Checkbox deselected ")


time.sleep(2)
driver.quit()
