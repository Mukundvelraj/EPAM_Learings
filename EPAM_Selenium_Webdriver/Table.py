from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = None
try:
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://cosmocode.io/automation-practice-webtable/")
    driver.maximize_window()
    driver.execute_script("window.scrollTo(0,5500)")
    rows =  driver.find_elements(By.TAG_NAME,"tr")
    print(f"Total row count: {len(rows)}")
    cells = driver.find_elements(By.TAG_NAME,"td")
    found = 0
    for row in rows:
        for cell in cells:
            if (cell.text == "India"):
                print(f"Successfully Found : {cell.text} ")
                found = True
                break
        if found == True:
            break
        else:
           print("India is not in the list")
except Exception as e:
    print(e)
finally:
    print("Press enter")
    input()