from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://the-internet.herokuapp.com/")
driver.maximize_window()

driver.execute_script("window.scrollTo(0,1000);")
time.sleep(3)
Navi =  driver.find_element(By.XPATH,'//a[normalize-space()="JavaScript Alerts"]')
Navi.click()
time.sleep(3)

simple = driver.find_element(By.XPATH,'//button[normalize-space()="Click for JS Alert"]')
time.sleep(3)
simple.click()
time.sleep(3)
alert = driver.switch_to.alert
alert_text = alert.text
time.sleep(3)
alert.accept()
time.sleep(3)

confirm =  driver.find_element(By.XPATH,'//button[normalize-space()="Click for JS Confirm"]')
time.sleep(3)
confirm.click()
time.sleep(3)
alert = driver.switch_to.alert
alert.accept()
time.sleep(3)
print("Successfully accepted")

confirm1 =  driver.find_element(By.XPATH,'//button[normalize-space()="Click for JS Confirm"]')
time.sleep(3)
confirm1.click()
time.sleep(3)
alert = driver.switch_to.alert
alert.dismiss()
time.sleep(3)
print(f"\nDeclined the Alert message")

user1 = driver.find_element(By.XPATH,'//button[normalize-space()="Click for JS Prompt"]')
time.sleep(3)
user1.click()
alert = driver.switch_to.alert
time.sleep(3)
alert.send_keys("Hi buddy Cool checking for the Prompt")
time.sleep(3)
alert.accept()
time.sleep(3)

# Close the browser
print(f"\nPress enter to close....")
input()
driver.quit()