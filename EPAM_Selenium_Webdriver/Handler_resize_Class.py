from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://demo.automationtesting.in/Register.html")
driver.maximize_window()
element = driver.find_element(By.XPATH,'//a[normalize-space()="Interactions"]')
actions = ActionChains(driver)
actions.move_to_element(element).click().perform()
time.sleep(5)
element1 = driver.find_element(By.XPATH,'//a[normalize-space()="Resizable"]')
actions.move_to_element(element1).click().perform()
time.sleep(5)
driver.execute_script("window.scrollTo(0,350)")
time.sleep(3)
resize_element = driver.find_element(By.CSS_SELECTOR,'.ui-resizable-handle.ui-resizable-se.ui-icon.ui-icon-gripsmall-diagonal-se')
resize_element_size = driver.find_element(By.ID,"resizable")
time.sleep(5)
print(f"Before resizing the size of the box : {resize_element_size.size}")
try:
    actions.drag_and_drop_by_offset(resize_element,200,200).perform()
except Exception as e:
    print(f"Error occurred: {e}")

time.sleep(5)
driver.minimize_window()
resize_element2_size = driver.find_element(By.ID,"resizable")
print(f"After resizing the size of the box : {resize_element2_size.size}")
input("Press Enter to exit...")
driver.quit()