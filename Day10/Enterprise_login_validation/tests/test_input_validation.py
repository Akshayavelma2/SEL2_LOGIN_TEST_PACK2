import pytest
import logging
from selenium.webdriver.common.by import By
from src.config import BASE_URL

@pytest.mark.smoke
def test_insert_data_and_login(driver):
    logging.info("Opening login page")
    driver.get(BASE_URL)

    inputs = driver.find_elements(By.TAG_NAME, "input")
    logging.info(f"Number of input fields found: {len(inputs)}")
    assert len(inputs) == 2

    username = inputs[0]
    password = inputs[1]

    test_username = "tomsmith"
    test_password = "wrongpassword"

    logging.info(f"Username length: {len(test_username)}")
    logging.info(f"Password length: {len(test_password)}")

    assert len(test_username) >= 3
    assert len(test_password) >= 5

    username.send_keys(test_username)
    password.send_keys(test_password)

    login_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    logging.info("Clicking login button")
    login_btn.click()

    flash_msg = driver.find_element(By.ID, "flash")
    assert flash_msg.is_displayed()

    logging.info("Login attempted and message displayed")