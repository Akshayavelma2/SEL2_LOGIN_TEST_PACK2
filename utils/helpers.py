from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

DEFAULT_TIMEOUT = 10

def wait_for(driver, locator, timeout=DEFAULT_TIMEOUT):
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))

def click(driver, locator, timeout=DEFAULT_TIMEOUT):
    element = wait_for(driver, locator, timeout)
    element.click()
    return element

def type_text(driver, locator, text, timeout=DEFAULT_TIMEOUT, clear=True):
    element = wait_for(driver, locator, timeout)
    if clear:
        element.clear()
    element.send_keys(text)
    return element