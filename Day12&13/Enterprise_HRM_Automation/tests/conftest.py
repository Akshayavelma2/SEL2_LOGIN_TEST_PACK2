# pytest auto loads it
# No import required
# Shared all accrossed tests
# Corporate stand

import pytest
import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

# Configure logging
# mandatory in sorporate QA
# Tracking execution and debugging
logging.basicConfig(
    level=logging.INFO,
    filename='logs/execution.log',
    format='%(asctime)s - %(levelname)s - %(message)s'
)

#Fixture to initialize and quit the Webdriver
@pytest.fixture(scope="function")
def driver():
    logging.info("Setting up WebDriver")
    # setup chrome WebDriver using webdriver_manager
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    # Maximize the browser window
    driver.maximize_window()

    yield driver # Provide the fixture value to the test

    logging.info("Quitting WebDriver")
    driver.quit() # Quit the WebDriver after the test is done