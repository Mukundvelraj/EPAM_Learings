from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import requests
driver = None

try:
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    url =  "https://jqueryui.com/"
    driver.get(url)
    driver.maximize_window()
    links = driver.find_elements(By.TAG_NAME,"a")
    print(f"\nTotal numbers of links : {len(links)}")
    count = 0
    for check in links:
        href = check.get_attribute('href')
        if not href or href == '#':
            continue
        try:
            # Make a request to check the status of the URL
            response = requests.get(href)
            if response.status_code >= 400:
                print(f"\n{href} : response code {response.status_code}")
                count += 1
        
        except requests.exceptions.RequestException as e:
            print(f"\nError with {href}: {e}")
            count += 1
        
    print(f"\nTotal number of Dead link :{count}")
except Exception as e:
    print(f"Exception : {e}")

finally:
    print("\nPress enter to close the browser")
    input()
    driver.quit()