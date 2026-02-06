import pytest
from src.config import BASE_URL
import logging
from selenium.webdriver.common.by import By
@pytest.mark.smoke
def test_login_page_loads(driver):
    logging.info("pages loaded")
    driver.get(BASE_URL)
    assert "The Internet" in driver.title
@pytest.mark.smoke
def test_login_form_present(driver):
    logging.info("test_login")
    driver.get(BASE_URL)
    username_field = driver.find_element(By.ID, "username")
    password_field = driver.find_element(By.ID,"password")
    login_button = driver.find_element(By.CSS_SELECTOR,"button[type='submit']")
    assert username_field.is_displayed()
    assert password_field.is_displayed()
    assert login_button.is_displayed()