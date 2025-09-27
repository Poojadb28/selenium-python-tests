import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

def test_your_profile(browser):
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

    #click on your profile
    wait.until(EC.element_to_be_clickable((By.XPATH,"//p[normalize-space()='Your Profile']"))).click()
    time.sleep(2)

    #Take screenshot
    browser.save_screenshot("before_update_profile.png")

    #click on edit icon
    wait.until(EC.element_to_be_clickable((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[1]/button[1]/*[name()='svg'][1]"))).click()
    time.sleep(2)

    #update the name in first name field
    first_name = wait.until(EC.presence_of_element_located((By.XPATH, '//input[@placeholder="First Name"]')))
    first_name.send_keys(Keys.CONTROL + "a")   # select all existing text
    first_name.send_keys(Keys.DELETE)          # clear old text
    first_name.send_keys("Pooja")  # type new data
    time.sleep(2)

    #Enter the DOB
    date_of_birth=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Date Of Birth']")))
    date_of_birth.send_keys(Keys.CONTROL+"a")
    date_of_birth.send_keys(Keys.DELETE)
    date_of_birth.send_keys("12.11.2000")
    time.sleep(2)

    #click on update button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Update']"))).click()
    time.sleep(2)

    #Take screenshot
    browser.save_screenshot("after_update_profile.png")

    #click back icon to redirect to dashboard
    wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@class='MuiBox-root css-1all2le']//*[name()='svg']"))).click()
    time.sleep(2)

    # Assertion - check if the redirected URL is as expected
    expected_url = "https://d3kmooydrmpt7b.cloudfront.net/CustomLayout/DashboardScreen"  
    current_url = browser.current_url

    assert current_url == expected_url, f"Login failed: Expected {expected_url} but got {current_url}"






    








