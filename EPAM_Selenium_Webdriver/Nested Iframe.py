from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://the-internet.herokuapp.com/")
driver.maximize_window()

# Locate and click "Frames"
element = driver.find_element(By.XPATH, "//a[normalize-space()='Frames']")
driver.execute_script("arguments[0].scrollIntoView(false)", element)
time.sleep(5)
element.click()
time.sleep(5)

# Locate and click "Nested Frames"
navi = driver.find_element(By.XPATH, '//a[normalize-space(text())="Nested Frames"]')
navi.click()
time.sleep(5)

# Locate the frameset using XPath
driver.switch_to.frame("frame-top")

# Now interact with elements inside the frame
driver.switch_to.frame("frame-left")

tex =  driver.find_element(By.TAG_NAME, "body").text
print(f"First row hending : {tex}")

driver.switch_to.default_content()

driver.switch_to.frame("frame-bottom")
bot = driver.find_element(By.TAG_NAME,"body")
print(f"Bottom heading : {bot.text}")

driver.switch_to.default_content()
# Close the browser
print(f"\nPress enter to close...."),
input()
driver.quit()
