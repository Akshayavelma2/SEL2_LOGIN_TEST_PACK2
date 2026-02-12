from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

def login(driver, username, password):
    wait = WebDriverWait(driver, 10)

    # Enter credentials
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).clear()
    driver.find_element(By.NAME, "username").send_keys(username)

    driver.find_element(By.NAME, "password").clear()
    driver.find_element(By.NAME, "password").send_keys(password)

    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    # ✅ Handle BOTH valid and invalid login
    try:
        wait.until(EC.presence_of_element_located((By.XPATH, "//aside")))
    except TimeoutException:
        # Invalid login → stay on login page
        pass
