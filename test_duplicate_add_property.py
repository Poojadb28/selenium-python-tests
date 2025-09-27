import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_duplicate_add_property(browser):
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

    #Click on add property
    wait.until(EC.element_to_be_clickable((By.XPATH,"//p[normalize-space(text())='Add Property']"))).click()
    time.sleep(5)

    #create property
    #Enter Property name
    wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Property Name']"))).send_keys("demo_property1")
    time.sleep(2)

    #Select type 
    wait.until(EC.element_to_be_clickable((By.XPATH,"//div[text()='Home']"))).click()
    time.sleep(2)

    #Enter address
    wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Enter Address']"))).send_keys("224 West 57th Street, New York, NY 10019")
    time.sleep(2)

    #Click on submit
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Submit']"))).click()
    time.sleep(3)

    # Wait until the success toast contains the expected text
    expected_msg = "You have already added a property with this address."
    toast = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'You have already added a property with this address.')]")))

    # Now fetch and assert text
    actual_msg = toast.text.strip()
    assert actual_msg == expected_msg, f"Expected '{expected_msg}', but got '{actual_msg}'"

    #Take Screenshot after submit
    browser.save_screenshot("duplicate_property_adding.png")