# conftest.py
import pytest
from selenium import webdriver

# Fixture to launch and quit browser
@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    driver.maximize_window() 
    yield driver
    driver.quit()



