import pytest
from src.config import BASE_URL, VALID_USER, EXPECTED_MESSAGES
from src.actions import open_login_page, perform_login, get_flash_message


@pytest.mark.regression
def test_valid_login(driver):
    open_login_page(driver, BASE_URL)

    perform_login(
        driver,
        VALID_USER["username"],
        VALID_USER["password"]
    )

    message = get_flash_message(driver)
    assert EXPECTED_MESSAGES["success"] in message