import pytest
from src.config import BASE_URL
from src.actions.login_actions import perform_login
from src.actions.dashboard_actions import click_menu_item_by_name


@pytest.mark.regression
def test_dashboard_ui_elements(driver):
    # Navigate to the application URL
    driver.get(BASE_URL)
    
    # Perform login with valid credentials
    perform_login(driver, "Admin", "admin123")

    result=click_menu_item_by_name(driver,"PIM")
    assert result,"Failed to click on 'PIM' menu items"