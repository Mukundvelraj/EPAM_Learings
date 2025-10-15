from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import requests
driver = None
try:
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    url =  "https://the-internet.herokuapp.com/broken_images"
    driver.get(url)
    driver.maximize_window()
    img = driver.find_elements(By.TAG_NAME,"img")
    print(f"Total number of images : {len(img)}")
    count = 0
    for images in img:
        src = images.get_attribute("src")
        if src is None:
            continue
        try:
            response = requests.get(src)
            if response.status_code >= 400:
                print(f"Code : {response.status_code} , Broken Image : {src}")
                count += 1        
            else:
                print(f"Working Images : {src}")
        except requests.exceptions.RequestException as e:
            print(f"Error out of box {e}")
    print(f"Total number of broken images: {count}")
except Exception as e:print("e")
finally:
    print("Press enter to close the browser")
    input()
    driver.quit()