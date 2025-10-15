from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://the-internet.herokuapp.com/")
driver.maximize_window()
element =  driver.find_element(By.XPATH,"//a[normalize-space()='Frames']")
driver.execute_script("arguments[0].scrollIntoView(false)",element)
time.sleep(5)
element.click()
time.sleep(5)
navi = driver.find_element(By.XPATH,'//a[normalize-space()="iFrame"]')
navi.click()
close = driver.find_element(By.CSS_SELECTOR,'div[aria-label="Close"] svg')
close.click()
driver.switch_to.frame('mce_0_ifr')
content =  driver.find_element(By.XPATH,"//p[normalize-space()='Your content goes here.']")
print(f"\nEnterted content in the iframe box : {content.text}")
driver.switch_to.default_content()
driver.back()
time.sleep(3)
driver.back()
driver.execute_script("window.scrollTo(0,0)")
print(f"\nPress enter to close....")
input()
driver.quit()