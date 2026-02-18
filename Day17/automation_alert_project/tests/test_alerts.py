import pytest
from selenium.webdriver.common.by import By
from utils.alert_handler import get_alert_text, accept_alert, dismiss_alert, send_keys_to_alert, wait_for_alert
from src.config import BASE_URL

def test_simple_alert(driver):
    driver.get(BASE_URL)
    driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
    
    assert wait_for_alert(driver) is not None, "Expected an alert to be present but it was not found."

    alert_text = get_alert_text(driver)
    assert alert_text == "I am a JS Alert", f"Expected alert text to be 'I am a JS Alert' but got '{alert_text}'"
    
    accepted = accept_alert(driver)
    assert accepted, "Failed to accept the alert"