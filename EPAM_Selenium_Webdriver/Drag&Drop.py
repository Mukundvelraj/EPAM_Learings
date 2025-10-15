from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

driver=webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://the-internet.herokuapp.com/")
driver.maximize_window()
driver.find_element(By.XPATH,'//a[normalize-space()="Drag and Drop"]').click()
time.sleep(5)
first_element = driver.find_element(By.ID,"column-a")
second_element = driver.find_element(By.ID,"column-b")
time.sleep(2)
actions =  ActionChains(driver)
actions.drag_and_drop(first_element,second_element).perform()
time.sleep(5)

print("Enter the button...to close me")
input()
driver.quit()