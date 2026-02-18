from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


def get_current_window_handle(driver):
    return driver.current_window_handle


def wait_for_new_window(driver, current_handles, timeout=10):
    try:
        WebDriverWait(driver, timeout).until(
            EC.number_of_windows_to_be(len(current_handles) + 1)
        )
        return True
    except TimeoutException:
        return False


def switch_to_new_window(driver, parent_handle):
    for handle in driver.window_handles:
        if handle != parent_handle:
            driver.switch_to.window(handle)
            return handle
    return None


def close_current_window_and_return(driver, parent_handle):
    driver.close()
    driver.switch_to.window(parent_handle)