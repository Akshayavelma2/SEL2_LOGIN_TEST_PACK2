import pytest
from src.config import BASE_URL
from src.actions.login_actions import perform_login

@pytest.mark.regression
def test_valid_login(driver):
    driver.get(BASE_URL)
    perform_login(driver,username="Admin",password="admin123")
    assert "dashboard" in driver.current_url.lower(),"user is not on the dashboard after login"