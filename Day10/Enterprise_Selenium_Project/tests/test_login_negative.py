import pytest
from src.config import BASE_URL, INVALID_USER, EXPECTED_MESSAGES
from src.actions import open_login_page, perform_login, get_flash_message


@pytest.mark.regression
@pytest.mark.parametrize("user", INVALID_USER)
def test_invalid_login(driver, user):
    open_login_page(driver, BASE_URL)

    perform_login(
        driver,
        user["username"],
        user["password"]
    )

    message = get_flash_message(driver)

    if user["username"] != "tomsmith":
        assert EXPECTED_MESSAGES["invalid_username"] in message
    else:
        assert EXPECTED_MESSAGES["invalid_password"] in message