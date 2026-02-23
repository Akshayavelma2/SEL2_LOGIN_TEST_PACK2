<<<<<<< HEAD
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
=======
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import os
import time

def wait_for_element(driver, by, value, timeout=10):
    try:
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((by, value))
        )
    except TimeoutException:
        take_screenshot(driver)
        raise

def click(driver, by, value):
    element = wait_for_element(driver, by, value)
    element.click()

def type_text(driver, by, value, text):
    element = wait_for_element(driver, by, value)
    element.clear()
    element.send_keys(text)

def get_text(driver, by, value):
    element = wait_for_element(driver, by, value)
    return element.text

def take_screenshot(driver):
    folder = "reports/screenshots"
    os.makedirs(folder, exist_ok=True)
    timestamp = str(int(time.time()))
    driver.save_screenshot(f"{folder}/error_{timestamp}.png")
>>>>>>> 83a873ad0fc72a20751628560b3fe16c2df3fb66
