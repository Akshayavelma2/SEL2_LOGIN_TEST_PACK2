import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.regression
def test_dashboard_menu_validation(logged_in_browser):
    browser = logged_in_browser
    wait = WebDriverWait(browser, 15)

    menu_items = wait.until(
        EC.presence_of_all_elements_located(
            (By.XPATH, "//aside//span[contains(@class,'oxd-main-menu-item--name')]")
        )
    )

    # Task requirement 1: At least 5 menu items
    assert len(menu_items) >= 5, "Less than 5 menu items found"

    # Task requirement 2: Each menu item text should not be empty
    for item in menu_items:
        assert item.text.strip() != "", "Menu item text is empty"

