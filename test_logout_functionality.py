from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time

def test_logout_functionality(browser):
    wait=WebDriverWait(browser,10)
    browser.get("https://d3kmooydrmpt7b.cloudfront.net/")

    # Enter registered owner email 
    wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/input[1]"))).send_keys("poojadb2803@gmail.com")
    time.sleep(2)

    # Enter Password
    wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/input[1]"))).send_keys("test1234")
    time.sleep(2)

    # Click "Login"
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Login']"))).click()
    time.sleep(5)

    #click on below profile icon
    wait.until(EC.element_to_be_clickable((By.XPATH,"//*[name()='path' and contains(@d,'M12 12c2.2')]"))).click()
    time.sleep(2)

    #click on logout icon
    wait.until(EC.element_to_be_clickable((By.XPATH,"//p[normalize-space()='Logout']"))).click()
    time.sleep(2)

    # Assertion - check if the redirected URL is as expected
    expected_url = "https://d3kmooydrmpt7b.cloudfront.net/"  
    current_url = browser.current_url

    assert current_url == expected_url, f"Login failed: Expected {expected_url} but got {current_url}"


