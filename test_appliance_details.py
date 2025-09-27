import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_appliance_details(browser):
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

    # Locate the dropdown element and select property(property_1)
    dropdown = wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/input[1]"))).click()
    time.sleep(2)
    option = wait.until(EC.element_to_be_clickable((By.XPATH,"//li[normalize-space()='demo_property2']"))).click()
    time.sleep(2)

    #click on "see all" in appliance details
    wait.until(EC.element_to_be_clickable((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[2]/div[2]/div[1]/div[1]/div[1]/button[1]"))).click()
    time.sleep(5)

    #click on "view more" option in Household Refrigerator
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='View more']"))).click()
    time.sleep(2)

    #Take screenshot
    browser.save_screenshot("appliance_details.png")

    #click on manual link
    manual_link=wait.until(EC.element_to_be_clickable((By.XPATH,"//div[normalize-space(text())='Link']")))
    manual_link.click()
    time.sleep(5)

    # Switch to the newly opened tab
    browser.switch_to.window(browser.window_handles[-1])

    expected_pdf = "https://odin-data-2025.s3.us-east-1.amazonaws.com/Manuals/LG/Refrigerator/Owners%20Manual_LMXC23796S.pdf"
    assert expected_pdf in browser.current_url, f"Expected {expected_pdf}, but got {browser.current_url}"

    # Close PDF tab and switch back
    browser.close()
    browser.switch_to.window(browser.window_handles[0])

    
    #click on youtube link
    wait.until(EC.element_to_be_clickable((By.XPATH,"//*[name()='svg' and contains(@class,'MuiSvgIcon-root') and contains(@class,'css-la3ijy')]"))).click()
    time.sleep(5)
    
    # Switch to new tab
    browser.switch_to.window(browser.window_handles[-1])
    assert "youtube" in browser.current_url.lower(), "YouTube link did not open"

    # Close YouTube tab and switch back
    browser.close()
    browser.switch_to.window(browser.window_handles[0])




     


