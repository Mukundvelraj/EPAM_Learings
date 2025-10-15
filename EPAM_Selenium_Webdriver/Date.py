from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from datetime import datetime, timedelta
from selenium.webdriver import Keys

day =  int(input("Enter the day to be selected : "))
month = input("Enter the month to be selected: ").capitalize()
year = int(input("Enter the Full year to be selected : "))

selected_date = datetime.strptime(f"{day} {month} {year}", "%d %B %Y")

driver =  webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.globalsqa.com/demo-site/datepicker/")
driver.maximize_window()
driver.execute_script("window.scrollTo(0,100)")
time.sleep(3)
driver.find_element(By.CLASS_NAME,"close_img").click()
frame = driver.find_element(By.XPATH,'//iframe[@class="demo-frame lazyloaded"]')
driver.switch_to.frame(frame)

current_date = datetime.now()

# Using loop function to select the date
driver.find_element(By.ID,"datepicker").click()
while True:
    displayed_month = driver.find_element(By.CLASS_NAME,"ui-datepicker-month").text
    displayed_year = driver.find_element(By.CLASS_NAME,"ui-datepicker-year").text
    
    if current_date.date() > selected_date.date():
        if displayed_month == month and displayed_year == str(year):
            driver.find_element(By.XPATH,f'//a[@class="ui-state-default"][text()="{day}"]').click()
            break
        else:
            driver.find_element(By.XPATH,'//span[@class="ui-icon ui-icon-circle-triangle-w"]').click()
            time.sleep(2)
    else:
        if displayed_month == month and displayed_year == str(year):
            driver.find_element(By.XPATH,f'//a[@class="ui-state-default"][text()="{day}"]').click()
            break
        else:
            driver.find_element(By.XPATH,'//span[@class="ui-icon ui-icon-circle-triangle-e"]').click()
            time.sleep(2)

print(f"Displayed day: {day}, Displayed Month: {displayed_month}, Displayed Year: {displayed_year}")  #Debugging line

print("Press Enter to close.......")
input()
driver.quit()