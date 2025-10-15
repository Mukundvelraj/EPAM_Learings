from selenium import webdriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service 
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
url = "https://the-internet.herokuapp.com"
driver.get(url)
driver.maximize_window()
time.sleep(5)
Navi = driver.find_element(By.XPATH,"//a[normalize-space()='Dropdown']")
Navi.click()
time.sleep(5)
check =  driver.find_element(By.TAG_NAME,"h3")
if check.text == "Dropdown List":
    dp = driver.find_element(By.ID,"dropdown")
    select = Select(dp)
    time.sleep(5)
    #select by index ------------------1 selecting 1st option
    select.select_by_index(1)
    time.sleep(5)
    # Selecting by Value --------------2 selecting 2nd option
    select.select_by_value("2")
    time.sleep(5)
    # Selecting by visible text -------3 selecting again 1st option
    select.select_by_visible_text("Option 1")
    print(f"\nSuccessfully Passed the Testcase & Dropdown selected")
else:
    print(f"\nNot driected to Corret page")
# Total count of the dropdown option    
count = len(select.options)
print(f"\ntotal count of options in the list: {count}")

# for loop to find the "Option 2" untill interation runs
for opt in select.options:
    if opt.text == "Option 2":
        select = Select(dp)
        select.select_by_visible_text("Option 2")
        print(f"\nSelected options for Matched : {opt.text}")
    else:
        print(f"\nNot Matched: {opt.text}")

# Before closing the browser
input("\nPress Enter to Close the browser")