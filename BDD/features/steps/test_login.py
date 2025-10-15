from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


@given('the user is on the SauceDemo login page')
def step_login_page(context):
    context.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    context.driver.get("https://www.saucedemo.com/v1/index.html")
    time.sleep(3)

@when('the user enters username "{username}" and password "{password}"')
def step_credentials(context,username,password):
    context.driver.find_element(By.ID,"user-name").send_keys(username)
    context.driver.find_element(By.ID,"password").send_keys(password)
    time.sleep(3)

@when('clicks the login button')
def step_click_button(context):
    context.driver.find_element(By.ID,"login-button").click()
    time.sleep(3)

@then('the webpage title should be "{title}"')
def step_assert(context,title):
    assert context.driver.title == title

@then('the product label should be "{expected_label}"')
def step_homepage_verification(context,expected_label):
    actual_label = context.driver.find_element(By.XPATH, "//span[@class='title']").text
    assert expected_label == actual_label
    time.sleep(3)




