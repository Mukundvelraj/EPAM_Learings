import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.options import Options

@pytest.fixture(params=["Chrome","firefox"])
def driver(request):
    if request.param == "Chrome":
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    elif request.param == "firefox":
        options = Options()
        options.binary_location = "C:/Program Files/Mozilla Firefox/firefox.exe"        
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()), options=options)
    else:
        return ValueError("Not valid")
    yield driver
    driver.minimize_window()
    
def test_browser_check(driver):
    driver.get("https://www.saucedemo.com/v1/index.html")
    driver.maximize_window()
    assert "Swag Labs" in driver.title
