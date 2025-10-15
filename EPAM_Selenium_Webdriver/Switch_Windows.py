from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = None
try:
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    url = "https://www.youtube.com/"
    driver.get(url)
    
    Navi = driver.switch_to.new_window('tab')
    driver.get("https://www.hotstar.com/in")

    Navi = driver.switch_to.new_window('tab')
    driver.get("https://www.saucedemo.com/v1/cart.html")
    
    count = driver.window_handles
    print(f"\nTotal num of tabs : {len(count)}")
    
    current = driver.current_window_handle
    print(f"\nCurrently using tabs : {current}")
    
    first_tab = driver.window_handles[0]
    if current != first_tab:
        time.sleep(3)
        driver.switch_to.window(first_tab)
        time.sleep(3)
    else:
        driver.switch_to.new_window('tab')
    search =  driver.find_element(By.XPATH,"//input[@placeholder='Search']")
    search.send_keys("Tamil Songs")
    time.sleep(5)
    search1 = driver.find_element(By.CSS_SELECTOR,"button[title='Search'] yt-icon div")
    search1.click()
    time.sleep(5)
    song = driver.find_element(By.XPATH,"//yt-formatted-string[@aria-label='KANIMAA Lyrical Video - RETRO | Suriya | Karthik Subbaraj | Pooja Hegde | Santhosh Narayanan']")
    song.click()
    full = driver.find_element(By.XPATH,"//button[@title='Full screen (f)']")
    full.click()
except Exception as e:
    print(e)
finally:
    print("\nSuccessfully passed")
    print("\nPress the enter to Close")
    input()