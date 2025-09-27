import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 

def test_forgot_password(browser):
    wait = WebDriverWait(browser, 10)
    browser.get("https://d3kmooydrmpt7b.cloudfront.net/")

    #Click on forgot password
    wait.until(EC.element_to_be_clickable((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[3]/p[1]"))).click()
    time.sleep(2)

    #Enter email
    wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/input[1]"))).send_keys("poojadb2803@gmail.com")
    time.sleep(2)

    #Click on Get Otp
    wait.until(EC.element_to_be_clickable((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/button[1]"))).click()
    time.sleep(2)

    # Pause here to manually enter OTP from email
    otp = input("Please enter the OTP you received: ")

    #Fill otp
    for i, digit in enumerate(otp, start=1):
        field_xpath = f"//input[@aria-label='Please enter OTP character {i}']"
        wait.until(EC.presence_of_element_located((By.XPATH, field_xpath))).send_keys(digit)

    #Click Verify OTP
    wait.until(EC.element_to_be_clickable((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/button[1]"))).click()
    time.sleep(2)

    #Enter new password
    wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/input[1]"))).send_keys("test1234")
    time.sleep(2)

    #Enter confirm password
    wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/input[1]"))).send_keys("test1234")
    time.sleep(2)

    #Click on Submit
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Submit']"))).click()
    time.sleep(5)

    #login with new password
    # Enter owner email 
    wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/input[1]"))).send_keys("poojadb2803@gmail.com")
    time.sleep(2)

    # Enter new Password
    wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/input[1]"))).send_keys("test1234")
    time.sleep(2)

    # Click "Login"
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Login']"))).click()
    time.sleep(5)

    # Assertion - check if the redirected URL is as expected
    expected_url = "https://d3kmooydrmpt7b.cloudfront.net/CustomLayout/DashboardScreen"  
    current_url = browser.current_url

    assert current_url == expected_url, f"Login failed: Expected {expected_url} but got {current_url}"










