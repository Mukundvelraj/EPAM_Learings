from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://demo.automationtesting.in/Datepicker.html")
driver.maximize_window()
hover_element = driver.find_element(By.XPATH,'//a[@class="dropdown-toggle"]')
actions = ActionChains(driver)
actions.move_to_element(hover_element)
actions.perform()
time.sleep(3)
element = driver.find_element(By.XPATH,'//a[normalize-space()="Frames"]')
actions.move_to_element(element).click().perform()
time.sleep(5)

print("Press Enter to close.......")
input()
driver.quit()