import pytest
import logging
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from src.config import BASE_URL
from src.actions.login_actions import perform_login

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    filename="logs/execution.log"
)

@pytest.fixture(scope="session")
def driver():
    logging.info("Setting up the Chrome WebDriver")

    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=chrome_options)

    yield driver

    driver.quit()


@pytest.fixture(scope="session")
def logged_in_driver(driver):
    driver.get(BASE_URL)
    perform_login(driver, "Admin", "admin123")
    return driver