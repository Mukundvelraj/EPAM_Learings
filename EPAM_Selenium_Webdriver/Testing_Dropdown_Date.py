from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from datetime import datetime, timedelta
from selenium.webdriver import Keys

# User input for the date
day = int(input("Enter the day to be selected : "))
month = input("Enter the month to be selected: ").capitalize()  # Capitalizing the first letter of month
year = int(input("Enter the Full year to be selected : "))

# Convert user input into a datetime object
selected_date = datetime.strptime(f"{day} {month} {year}", "%d %B %Y")

# Initialize the WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.globalsqa.com/demo-site/datepicker/")
driver.maximize_window()
driver.execute_script("window.scrollTo(0,100)")
time.sleep(3)

# Close the popup image
driver.find_element(By.CLASS_NAME, "close_img").click()

# Switch to the iframe
frame = driver.find_element(By.CSS_SELECTOR, "iframe.demo-frame")
driver.switch_to.frame(frame)

# Get current date
current_date = datetime.now()

# Clicking on the date input field to open the calendar
driver.find_element(By.ID, "datepicker").click()

# Loop to select the date
while True:
    displayed_month = driver.find_element(By.CLASS_NAME, "ui-datepicker-month").text
    displayed_year = driver.find_element(By.CLASS_NAME, "ui-datepicker-year").text
    
    # If the current date is later than the selected date
    if current_date.date() > selected_date.date():
        if displayed_month == month and displayed_year == str(year):
            # Select the day if the month and year match
            driver.find_element(By.XPATH, f'//a[@class="ui-state-default"][text()="{day}"]').click()
            break
        else:
            # Navigate to the previous month
            driver.find_element(By.XPATH, '//span[@class="ui-icon ui-icon-circle-triangle-w"]').click()
            time.sleep(2)
    else:
        if displayed_month == month and displayed_year == str(year):
            # Select the day if the month and year match
            driver.find_element(By.XPATH, f'//a[@class="ui-state-default"][text()="{day}"]').click()
            break
        else:
            # Navigate to the next month
            driver.find_element(By.XPATH, '//span[@class="ui-icon ui-icon-circle-triangle-e"]').click()
            time.sleep(2)

# Wait for user input before closing the browser
print("Press Enter to close.......")
input()
driver.quit()
