import pytest
import logging
from src.config import BASE_URL
from src.actions.login_actions import perform_login, get_login_error_message


@pytest.mark.negative
@pytest.mark.parametrize(
    "username, password",
    [
        ("Admin", "wrongpassword"),
        ("wronguser", "admin123")
    ]
)
def test_invalid_login(driver, username, password):
    logging.info("Starting invalid login test")

    # Always start from login page
    driver.get(BASE_URL)

    # Perform login with invalid credentials
    perform_login(driver, username, password)

    # Get the error message
    error_message = get_login_error_message(driver)

    # Validate error message
    assert "Invalid" in error_message, \
        f"Expected 'Invalid credentials' but got '{error_message}'"
