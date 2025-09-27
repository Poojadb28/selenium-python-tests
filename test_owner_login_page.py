import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_owner_login(browser):
    wait = WebDriverWait(browser, 10)
    browser.get("https://d3kmooydrmpt7b.cloudfront.net/")

    # Enter registered owner email 
    wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/input[1]"))).send_keys("poojadb2803@gmail.com")
    time.sleep(2)

    # Enter Password
    wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/input[1]"))).send_keys("test1234")
    time.sleep(2)

    # Click on show password
    wait.until(EC.element_to_be_clickable((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/*[name()='svg'][2]"))).click()
    time.sleep(2)

    # Click "Login"
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Login']"))).click()
    time.sleep(5)

    # Assertion - check if the redirected URL is as expected
    expected_url = "https://d3kmooydrmpt7b.cloudfront.net/CustomLayout/DashboardScreen"  
    current_url = browser.current_url

    assert current_url == expected_url, f"Login failed: Expected {expected_url} but got {current_url}"

# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# USERNAME = "poojadb_0wxb5Y"   
# ACCESS_KEY = "2SuVgQZzdkdSeVeACxjZ"  

# # Define options for Chrome
# options = webdriver.ChromeOptions()

# # Add BrowserStack-specific capabilities
# bstack_options = {
#     "os": "Windows",
#     "osVersion": "11",
#     "sessionName": "Owner Login Test"  
# }
# options.set_capability("bstack:options", bstack_options)

# # Create remote WebDriver (only 'options', no desired_capabilities anymore)
# browser = webdriver.Remote(
#     command_executor=f'https://{USERNAME}:{ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub',
#     options=options
# )

# def test_owner_login(browser):
#     wait = WebDriverWait(browser, 10)
#     browser.get("https://d3kmooydrmpt7b.cloudfront.net/")

#     # Enter registered owner email 
#     wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/input[1]"))).send_keys("poojadb2803@gmail.com")
#     time.sleep(2)

#     # Enter Password
#     wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/input[1]"))).send_keys("test1234")
#     time.sleep(2)

#     # Click on show password
#     wait.until(EC.element_to_be_clickable((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/*[name()='svg'][2]"))).click()
#     time.sleep(2)

#     # Click "Login"
#     wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Login']"))).click()
#     time.sleep(5)

#     # Assertion - check if the redirected URL is as expected
#     expected_url = "https://d3kmooydrmpt7b.cloudfront.net/CustomLayout/DashboardScreen"  
#     current_url = browser.current_url

#     assert current_url == expected_url, f"Login failed: Expected {expected_url} but got {current_url}"

# # Run the test
# test_owner_login(browser)
# browser.quit()
