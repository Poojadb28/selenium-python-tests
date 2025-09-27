import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys 

def test_edit_update_appliancedetails(browser):
    wait=WebDriverWait(browser,20)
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

    #click on view more in LG household refrigerator
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='View more']"))).click()
    time.sleep(2)

    #Take screenshot
    browser.save_screenshot("before_update_appliancedetails.png")

    #click on edit button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@class='MuiBox-root css-xguakw']//*[name()='svg']"))).click()
    time.sleep(2)

    #click on cancel button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Cancel']"))).click()
    time.sleep(2)

    #again click on edit button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@class='MuiBox-root css-xguakw']//*[name()='svg']"))).click()
    time.sleep(2)

    #edit document name
    document_name=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Document Name']")))
    document_name.send_keys(Keys.CONTROL+"a")   
    document_name.send_keys(Keys.DELETE)
    document_name.send_keys("Fridge Manual")
    time.sleep(2)

    #edit appliance name
    appliance_name=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Appliance Type Name']")))
    appliance_name.send_keys(Keys.CONTROL+"a")  
    appliance_name.send_keys(Keys.DELETE)
    appliance_name.send_keys("LG Refrigerator")
    time.sleep(2)

    #edit appliance brand
    appliance_brand=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Enter Brand']")))
    appliance_brand.send_keys(Keys.CONTROL+"a")
    appliance_brand.send_keys(Keys.DELETE)
    appliance_brand.send_keys("LG")
    time.sleep(2)

    #edit model number
    model_number=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Enter Model Number']")))
    model_number.send_keys(Keys.CONTROL+"a")
    model_number.send_keys(Keys.DELETE)
    model_number.send_keys("LMXS27965S/01")
    time.sleep(2)

    #edit power rating
    power_rating=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Enter Power Rating']")))
    power_rating.send_keys(Keys.CONTROL+"a")
    power_rating.send_keys(Keys.DELETE)
    power_rating.send_keys("115V ~ 60Hz 525W")
    time.sleep(2)

    #edit dimensions
    dimensions=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Dimensions']")))
    dimensions.send_keys(Keys.CONTROL+"a")
    dimensions.send_keys(Keys.DELETE)
    dimensions.send_keys("35 3/4(W) x 32 1/8(D) x 70 1/4(H) inch")
    time.sleep(2)

    #select floor
    dropdown = wait.until(EC.presence_of_element_located((By.XPATH,"//span[normalize-space()='Select Floor']"))).click()
    time.sleep(2)
    option = wait.until(EC.element_to_be_clickable((By.XPATH,"//li[normalize-space()='First Floor']"))).click()
    time.sleep(2)

    #select room
    dropdown = wait.until(EC.presence_of_element_located((By.XPATH,"//div[@role='combobox' and normalize-space()='Select Room']"))).click()
    time.sleep(2)
    option = wait.until(EC.element_to_be_clickable((By.XPATH,"//li[normalize-space()='KITCHEN']"))).click()
    time.sleep(2)

    #click on update button
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Update']"))).click()
    time.sleep(5)

    #Take screenshot
    browser.save_screenshot("after_update_appliancedetails.png")