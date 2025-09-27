import time
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

def test_home_details(browser):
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

    #click "see all" in home details
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space(text())='See All']"))).click()
    time.sleep(2)   

    #click on Bedroom
    wait.until(EC.element_to_be_clickable((By.XPATH,"//div[text()='LAUNDRY']"))).click()
    time.sleep(2)

     #Take screenshot
    browser.save_screenshot("before_update_homedetails.png")

    #click on edit button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@class='MuiBox-root css-xguakw']//*[name()='svg']"))).click()
    time.sleep(2)

    #click on cancel button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Cancel']"))).click()
    time.sleep(2)

    #again click on edit button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@class='MuiBox-root css-xguakw']//*[name()='svg']"))).click()
    time.sleep(2)

    #edit floor name
    floor_name=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Floor Name']")))
    floor_name.send_keys(Keys.CONTROL+"a")
    floor_name.send_keys(Keys.DELETE)
    floor_name.send_keys("First Floor")

    #edit room name
    floor_name=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Room Name']")))
    floor_name.send_keys(Keys.CONTROL+"a")
    floor_name.send_keys(Keys.DELETE)
    floor_name.send_keys("LAUNDRY")

    # First dropdown: Garage → Kitchen
    first_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='combobox'][normalize-space()='KITCHEN']")))
    first_dropdown.click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//li[normalize-space()='GARAGE']"))).click()
    time.sleep(2)

    # Second dropdown: Kitchen → Garage
    second_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='combobox'][normalize-space()='GARAGE']")))
    second_dropdown.click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//li[normalize-space()='KITCHEN']"))).click()

    #click on update button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Update']"))).click()
    time.sleep(5)

    # Wait for the success message to appear
    success_msg = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Floor and room updates applied successfully')]")))

    # Assert the text
    assert success_msg.text.strip() == "Floor and room updates applied successfully",f"Expected success message not found, got: {success_msg.text}"

    #Take screenshot
    browser.save_screenshot("after_update_homedetails.png")

