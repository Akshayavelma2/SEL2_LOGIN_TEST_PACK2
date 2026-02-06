import pytest
from selenium import webdriver
from selenium .webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

import logging

logging.basicConfig(
    level=logging.INFO,
    filename='logs/test_execution.log',
    format='%(asctime)s - %(levelname)s - %(message)s'
)
@pytest.fixture(scope="function")
def driver():
    driver=webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()