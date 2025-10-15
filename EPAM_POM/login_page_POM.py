from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators_POM import Locators

class Loginpage():
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,timeout=5)
        time.sleep(3)
    
    def username(self,username):
        self.wait.until(EC.visibility_of_element_located(*Locators.username)).send_keys(username)
        time.sleep(3)
    def password(self,password):
        self.wait.until(EC.visibility_of_element_located(*Locators.password)).send_keys(password)
    def click_bt(self):
        time.sleep(3)
        self.wait.until(EC.element_to_be_clickable(*Locators.login_button)).click()
    def logout(self):
        time.sleep(3)
        self.wait.until(EC.element_to_be_clickable(*Locators.three_button)).click()
        self.wait.until(EC.element_to_be_clickable(*Locators.log_button)).click()