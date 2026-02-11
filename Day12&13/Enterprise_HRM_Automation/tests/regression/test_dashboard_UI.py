import pytest
from src.config import BASE_URL
from src.actions.login_actions import perform_login
from src.actions.dashboard_actions import get_sidebar_menu_items, get_dashboard_header


@pytest.mark.regression
def test_dashboard_ui_elements(driver):
    # Navigate to the application URL
    driver.get(BASE_URL)
    
    # Perform login with valid credentials
    perform_login(driver, "Admin", "admin123")
    
    header = get_dashboard_header(driver)
    assert header == "Dashboard", f"Expected header to be 'Dashboard', but got '{header}'"

    # Get the sidebar menu items
    sidebar_menu_items = get_sidebar_menu_items(driver)
    
    assert len(sidebar_menu_items) > 0, "Sidebar menu items should be present"