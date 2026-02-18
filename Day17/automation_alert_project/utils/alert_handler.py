from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

def wait_for_alert(driver, timeout=10):
    try:
        WebDriverWait(driver, timeout).until(EC.alert_is_present())
        return driver.switch_to.alert
    except TimeoutException:
        print("No alert appeared within the specified timeout.")
        return None
    
def get_alert_text(driver):
    alert = wait_for_alert(driver)
    if alert:
        return alert.text
    return None
    
def accept_alert(driver):
    alert = wait_for_alert(driver)
    if alert:
        alert.accept()
        return True
    else:
        return False    
def dismiss_alert(driver):
    alert = wait_for_alert(driver)
    if alert:
        alert.dismiss()
        return True
    else:
        return False
def send_keys_to_alert(driver, keys):
    alert = wait_for_alert(driver)
    if alert:
        alert.send_keys(keys)
        return True

    return False