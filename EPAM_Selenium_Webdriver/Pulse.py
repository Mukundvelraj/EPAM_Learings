from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

a = webdriver.Chrome(service = Service(ChromeDriverManager().install()))
a.get("https://www.saucedemo.com/v1/index.html")
a.maximize_window()
time.sleep(2)
email_field = a.find_element(By.ID,"user-name")
email_field.send_keys("standard_user")
time.sleep(2)
    
# Enter password
password_field = a.find_element(By.XPATH, "//input[@id='password']")
password_field.send_keys("secret_sauce")
time.sleep(2)

button = a.find_element(By.XPATH,"//input[@id='login-button']")
assert not button.get_attribute("disabled")
button.click()
time.sleep(2)

success_page = a.find_element(By.XPATH, "//div[@class='product_label']")
assert success_page.text == "Products"
a.back()
time.sleep(5)
a.forward()
time.sleep(5)
a.minimize_window()
time.sleep(5)
a.maximize_window()
time.sleep(5)
s = [(400,509), (1024,1092), (768,675)]
try:
    for w,h in s:
        a.set_window_size(w,h)
        time.sleep(5)
finally:
    print("Login successfull")
a.maximize_window()
input("Press Enter to close the browser manually...")
