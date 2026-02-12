import pytest
import logging
from src.actions.dashboard_actions import (
    get_sidebar_menu_items,
    get_dashboard_header
)


@pytest.mark.regression
def test_dashboard_ui_elements(logged_in_driver):
    logging.info("Starting dashboard UI elements test")

    driver = logged_in_driver

    # Verify dashboard header
    header = get_dashboard_header(driver)
    assert header == "Dashboard", f"Expected 'Dashboard', but got '{header}'"

    # Verify sidebar menu items
    sidebar_menu_items = get_sidebar_menu_items(driver)
    assert len(sidebar_menu_items) > 0, "Sidebar menu items should be present"
