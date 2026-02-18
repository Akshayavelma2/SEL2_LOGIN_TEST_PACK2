import pytest
from selenium.webdriver.common.by import By
from utils.window_handler import (
    get_current_window_handle,
    wait_for_new_window,
    switch_to_new_window,
    close_current_window_and_return
)
from src.config import WINDOW_BASE_URL


def test_new_window_handling(driver):
    driver.get(WINDOW_BASE_URL)

    # Store parent window
    parent_handle = get_current_window_handle(driver)
    current_handles = driver.window_handles

    # Click link to open new window
    driver.find_element(By.LINK_TEXT, "Click Here").click()

    # Wait for new window
    assert wait_for_new_window(
        driver,
        current_handles
    ), "Expected a new window to open but it did not."

    # Switch to new window
    new_handle = switch_to_new_window(driver, parent_handle)
    assert new_handle is not None, "Failed to switch to the new window."

    # Validate new window header
    header = driver.find_element(By.TAG_NAME, "h3").text
    assert header == "New Window", \
        f"Expected header to be 'New Window' but got '{header}'."

    # Close new window and return to parent
    close_current_window_and_return(driver, parent_handle)

    # Validate returned to parent
    assert get_current_window_handle(driver) == parent_handle, \
        "Did not return to the parent window."

    # Validate parent page header
    original_header = driver.find_element(By.TAG_NAME, "h3").text
    assert original_header == "Opening a new window", \
        f"Expected header 'Opening a new window', but got '{original_header}'."