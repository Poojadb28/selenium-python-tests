import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_add_appliance(browser):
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

    #click "see all" in appliances details
    wait.until(EC.element_to_be_clickable((By.XPATH,"(//button[@type='button' and normalize-space()='See All'])[2]"))).click()
    time.sleep(2)

    #click on add appliance icon
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@class='MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium css-134ll4j']//*[name()='svg']"))).click()
    time.sleep(2)

    #enter the file name
    wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Enter']"))).send_keys("Gladiator")
    time.sleep(2)

    #click on drag files to upload icon
    wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@class='MuiBox-root css-bdlyfu']//*[name()='svg']"))).click()
    time.sleep(2)

    #Selct file to upload
    file_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))
    file_input.send_keys(r"C:\Users\pooja.db\Downloads\IMG_6017.jpeg")
    time.sleep(2)

    #click on submit button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Submit']"))).click()
    time.sleep(3)

    # Wait until the success toast contains the expected text
    expected_msg = "Uploaded successfully. Details will be extracted in the background."
    toast = wait.until(EC.presence_of_element_located((By.XPATH, "//div[contains(text(),'Uploaded successfully. Details will be extracted in the background.')]")))

    # Now fetch and assert text
    actual_msg = toast.text.strip()
    assert actual_msg == expected_msg, f"Expected '{expected_msg}', but got '{actual_msg}'"

    print("Captured Toast Message:", toast.text)

    #Take a screenshot after file upload
    browser.save_screenshot("after_adding_appliance.png")


