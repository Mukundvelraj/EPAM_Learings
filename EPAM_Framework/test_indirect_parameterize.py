import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture   
def browser(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    elif request.param == "firefox":
        driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()
                        
@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
def test_google(browser):
    browser.get("https://google.com")
    assert "Google" in browser.title
