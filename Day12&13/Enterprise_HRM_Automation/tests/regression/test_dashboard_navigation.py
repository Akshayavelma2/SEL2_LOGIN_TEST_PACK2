import pytest
from src.actions.dashboard_actions import click_menu_item_by_name, get_dashboard_header
import logging

# Expected sidebar menus
EXPECTED_MENUS = [
    "Admin",
    "PIM",
    "Leave",
    "Time",
    "Recruitment",
    "My Info",
    "Performance",
    "Dashboard",
    "Directory",
    "Maintenance",
    "Claim",
    "Buzz"
]

# ✅ STEP 2 — KEEP IT HERE (Below expected menus)
SPECIAL_HEADER_MAPPING = {
    "My Info": "PIM",
    "Maintenance": "Administrator Access",
    "Dashboard": "Dashboard"
}


@pytest.mark.regression
@pytest.mark.parametrize("menu_name", EXPECTED_MENUS)
def test_all_dashboard_menus(logged_in_driver, menu_name):
    logging.info("This is test_dashboard_navigation")

    driver = logged_in_driver

    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")

    result = click_menu_item_by_name(driver, menu_name)
    assert result, f"Failed to click '{menu_name}'"

    header = get_dashboard_header(driver)

    expected_header = SPECIAL_HEADER_MAPPING.get(menu_name, menu_name)

    assert expected_header.lower() in header.lower(), \
        f"Header mismatch for '{menu_name}'"