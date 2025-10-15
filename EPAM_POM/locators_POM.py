from selenium.webdriver.common.by import By
class Locators():
    username = (By.ID, "user-name")
    password = (By.ID, "password")
    login_button = (By.ID, "login-button")
    three_button =(By.CSS_SELECTOR,('div[class="bm-burger-button"] button)'))
    log_button = (By.ID, "logout_sidebar_link")
