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

    # Locate the dropdown element and select property(demo_property2)
    dropdown = wait.until(EC.presence_of_element_located((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/input[1]"))).click()
    time.sleep(2)
    option = wait.until(EC.element_to_be_clickable((By.XPATH,"//li[normalize-space()='demo_property2']"))).click()
    time.sleep(2)

    #click "see all" in home details
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space(text())='See All']"))).click()
    time.sleep(2)

    #Take screenshot
    browser.save_screenshot("home_details.png")

    # List of rooms to click
    rooms = [
    "BEDROOM","BATHROOM","KITCHEN","BREAKFAST NOOK","LIVING ROOM",
    "PATIO","GARAGE", "LAUNDRY", "DINING ROOM", "FOYER", "ENTRY", "MASTER BDRM","MASTER BATH",
    "CLOSET","SHOWER","OFFICE","BEDROOM"
]

    # Loop through each room and click
    for room in rooms:
        xpath = f"//div[normalize-space()='{room}'] | //div[contains(text(),'{room}')]"
        wait.until(EC.element_to_be_clickable((By.XPATH, xpath))).click()
        time.sleep(2)
        browser.save_screenshot(f"{room}.png")
        time.sleep(2)

   

    

    





    





   







