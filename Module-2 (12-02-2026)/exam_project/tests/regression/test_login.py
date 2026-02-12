import pytest
from src.actions.login_actions import login

@pytest.mark.regression
def test_valid_login(browser):
    login(browser, "Admin", "admin123")
    assert "dashboard" in browser.current_url.lower()

