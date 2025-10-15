from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

def browsing(url):
    driver=webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get(url)
    time.sleep(3)
    driver.maximize_window()
    element =  driver.find_element(By.XPATH,'//a[normalize-space()="Horizontal Slider"]')
    driver.execute_script("arguments[0].scrollIntoView(false)",element)
    time.sleep(3)
    element.click()
    check = driver.find_element(By.XPATH,'//h3[normalize-space()="Horizontal Slider"]').text
    time.sleep(3)
    if check == "Horizontal Slider":
        slider = driver.find_element(By.XPATH, '//input[@type="range"]')
        time.sleep(3)
        actions =  ActionChains(driver)
        actions.click_and_hold(slider).move_by_offset(35,0).release().perform()
        time.sleep(5)
    else:
        print("Navigated to wrong page")
    
    print("Enter the button...to close me")
    input()
    driver.quit()

url = "https://the-internet.herokuapp.com/"
browsing(url)