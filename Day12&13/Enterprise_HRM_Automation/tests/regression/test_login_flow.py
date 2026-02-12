import pytest
import logging
from src.config import BASE_URL
from src.actions.login_actions import perform_login


@pytest.mark.regression
def test_valid_login(driver):
    logging.info("Starting valid login test")

    driver.get(BASE_URL)
    perform_login(driver, "Admin", "admin123")

    assert "dashboard" in driver.current_url.lower()
