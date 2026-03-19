import pytest
from selenium import webdriver
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()


@pytest.mark.positive
def test_valid_login():
    driver.get("https://www.saucedemo.com/")
    # Title of the page
    print('Title of the page:', driver.title)

    #URL of the page
    print('Current URL:',driver.current_url)

    #Login to the application
    username = driver.find_element(By.ID, 'user-name')
    username.send_keys('standard_user')
    password = driver.find_element(By.ID,'password')
    password.send_keys('secret_sauce')
    login_button = driver.find_element(By.NAME,'login-button')
    login_button.click()
    driver.maximize_window()


    #URL of the page after login
    print('URL after login:',driver.current_url)

    #time.sleep(20)

    #Content of the page
    content_page = driver.page_source
    file = open('Webpage_task_10.txt',"w", encoding="utf-8")
    file.write(content_page)
    file.close()
    driver.quit()

@pytest.mark.Negative
def test_invalid_login():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    username = driver.find_element(By.ID, 'user-name')
    username.send_keys('standard_user')
    password = driver.find_element(By.ID, 'password')
    password.send_keys('secret_sauce12')
    login_button = driver.find_element(By.NAME, 'login-button')
    login_button.click()
    error_message = driver.find_element(By.ID, 'login_button_container').text

    assert 'Epic sadface: Username and password do not match any user in this service' in error_message
    print(error_message)
