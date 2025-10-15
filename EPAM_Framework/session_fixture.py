import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

@pytest.fixture(scope='session') # Check only once the Scope runs for Session
def driver():                    #(Prints before 7 After only once)
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    print(f"\nBefore the Yeild")
    yield driver
    print(f"\nAfter the Yelid")
    driver.quit()

def test_one(driver):
    driver.get("https://www.saucedemo.com/v1/index.html")
    driver.maximize_window()
    print(f"\nHello Boss inside me")

def test_two(driver):
    driver.find_element(By.ID,"user-name").send_keys("Hello Buddy")
    print(f"Entered Successfully")