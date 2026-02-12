from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging


def perform_login(driver, username, password):
    logging.info("Starting login action")
    wait = WebDriverWait(driver, 20)

    # Wait until login page is fully loaded
    wait.until(EC.url_contains("login"))

    # Locate fields
    username_field = wait.until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )

    password_field = wait.until(
        EC.visibility_of_element_located((By.NAME, "password"))
    )

    login_button = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))
    )

    # Enter credentials
    username_field.clear()
    username_field.send_keys(username)

    password_field.clear()
    password_field.send_keys(password)

    login_button.click()


def get_login_error_message(driver):
    logging.info("Fetching login error message")
    wait = WebDriverWait(driver, 15)

    error_message_element = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".oxd-alert-content-text")
        )
    )

    return error_message_element.text.strip()
