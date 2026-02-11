import pytest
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
    # Navigate to the application URL
    driver.get(BASE_URL)
    
    # Perform login with invalid credentials
    perform_login(driver, username, password)
    
    # Get the error message displayed on the login page
    error_message = get_login_error_message(driver)
    
    # Assert that the error message is correct
    assert error_message == "Invalid credentials",    f"Expected 'Invalid credentials' but got '{error_message}'"