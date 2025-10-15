from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from datetime import datetime, timedelta
from selenium.webdriver import Keys
from selenium.webdriver.support.select import Select

driver =  webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.globalsqa.com/demo-site/datepicker/")
driver.maximize_window()
driver.execute_script("window.scrollTo(0,100)")
time.sleep(3)
driver.find_element(By.XPATH,'//li[@id="DropDown DatePicker"]').click()
time.sleep(10)
driver.find_element(By.CSS_SELECTOR,'div[class="single_tab_div resp-tab-content resp-tab-content-active"]').click()
time.sleep(3)
frame = driver.find_element(By.XPATH,'//div[@class="single_tab_div resp-tab-content resp-tab-content-active"]//iframe[@class="demo-frame lazyloaded"]')
driver.switch_to.frame(frame)
driver.find_element(By.CSS_SELECTOR,"#datepicker").click()
time.sleep(3)
month_dp = driver.find_element(By.CSS_SELECTOR,".ui-datepicker-month")
select = Select(month_dp)
select.select_by_visible_text("Jul")
time.sleep(3)
year_dp = driver.find_element(By.CSS_SELECTOR,".ui-datepicker-year")
select = Select(year_dp)
select.select_by_visible_text("2026")
time.sleep(3)
driver.find_element(By.XPATH,'//a[@class="ui-state-default"][text()="15"]').click()
time.sleep(3)

print("Press Enter to close.......")
input()
driver.quit()
