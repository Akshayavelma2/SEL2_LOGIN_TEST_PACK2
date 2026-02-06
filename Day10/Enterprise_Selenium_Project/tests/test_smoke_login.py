import pytest
import logging
from src.config import BASE_URL


@pytest.mark.smoke
def test_login_page_loads(driver):
    logging.info("Login page loading")
    driver.get(BASE_URL)

    assert "The Internet" in driver.title