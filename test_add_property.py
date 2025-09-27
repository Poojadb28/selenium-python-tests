import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_add_property(browser):
    wait = WebDriverWait(browser, 30)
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
    wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Property Name']"))).send_keys("demo_property2")
    time.sleep(2)

    #Select type 
    wait.until(EC.element_to_be_clickable((By.XPATH,"//div[text()='Home']"))).click()
    time.sleep(2)

    #Enter address
    wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Enter Address']"))).send_keys("220 Elm Street, Fort Worth, TX 76102")
    time.sleep(2)

    #Click on submit
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Submit']"))).click()
    time.sleep(3)

    # Wait until the success toast contains the expected text
    expected_msg = "Property created successfully"
    toast = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Property created successfully')]")))

    # Now fetch and assert text
    actual_msg = toast.text.strip()
    assert actual_msg == expected_msg, f"Expected '{expected_msg}', but got '{actual_msg}'"

    #Take Screenshot after submit
    browser.save_screenshot("after_submit.png")

    #Upload Floor Plans
    #Enter file name
    wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Enter']"))).send_keys("floor")
    time.sleep(2)

    #click on drag files to upload icon
    wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@class='MuiBox-root css-bdlyfu']//*[name()='svg']"))).click()
    time.sleep(2)

    #Selct file to upload
    file_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))
    file_input.send_keys(r"C:\Users\pooja.db\Downloads\floorplan.png")
    time.sleep(2)

    #click on submit button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Submit']"))).click()
    time.sleep(3)

   # Wait until the success toast contains the expected text
    expected_msg = "Files uploaded successfully. Processing started."
    toast = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Files uploaded successfully. Processing started.')]")))

    # Now fetch and assert text
    actual_msg = toast.text.strip()
    assert actual_msg == expected_msg, f"Expected '{expected_msg}', but got '{actual_msg}'"

    print("Captured Toast Message:", toast.text)

    #Take a screenshot after file upload
    browser.save_screenshot("after_floorplan_upload.png")

    #click on next button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Next']"))).click()

    #upload appliances
    #Enter file name
    wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[2]/div[2]/div[1]/div[1]/div[1]/div[1]/div[1]/input[1]"))).send_keys("Fridge")
    time.sleep(2)

    #click on drag files to upload icon
    wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@class='MuiBox-root css-bdlyfu']//*[name()='svg']"))).click()
    time.sleep(2)

    #Selct file to upload
    file_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))
    file_input.send_keys(r"C:\Users\pooja.db\Downloads\IMG_5475.jpeg")
    time.sleep(2)

    #click on submit button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Submit']"))).click()
    time.sleep(10)

    # Wait until the success toast contains the expected text
    expected_msg = "Uploaded successfully. Details will be extracted in the background."
    toast = wait.until(EC.presence_of_element_located((By.XPATH, "//div[contains(text(),'Uploaded successfully. Details will be extracted in the background.')]")))

    # Now fetch and assert text
    actual_msg = toast.text.strip()
    assert actual_msg == expected_msg, f"Expected '{expected_msg}', but got '{actual_msg}'"

    print("Captured Toast Message:", toast.text)

    #Take a screenshot after file upload
    browser.save_screenshot("after_appliance_upload.png")

    #click on next button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Next']"))).click()
    time.sleep(5)

    #click on continue
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Continue']"))).click()
    time.sleep(5)

    # Locate the dropdown element
    dropdown = wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/input[1]"))).click()
    time.sleep(2)
    option = wait.until(EC.element_to_be_clickable((By.XPATH,"//li[normalize-space()='demo_property2']"))).click()
    time.sleep(2)

    #Take screenshot
    browser.save_screenshot("demo_property2.png")

    






