import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

VALID_USER = "tomsmith"
VALID_PASS = "SuperSecretPassword!"

def test_valid_login(driver):
    login = LoginPage(driver, driver.base_url)
    dash = DashboardPage(driver)

    login.open()
    login.login(VALID_USER, VALID_PASS)

    assert dash.is_logged_in() is True

def test_invalid_login_shows_error(driver):
    login = LoginPage(driver, driver.base_url)

    login.open()
    login.login("wrong", "wrong")

    msg = login.get_flash_message()
    assert "Your username is invalid!" in msg

def test_logout_after_login(driver):
    login = LoginPage(driver, driver.base_url)
    dash = DashboardPage(driver)

    login.open()
    login.login(VALID_USER, VALID_PASS)
    assert dash.is_logged_in() is True

    dash.logout()
    assert "/login" in driver.current_url