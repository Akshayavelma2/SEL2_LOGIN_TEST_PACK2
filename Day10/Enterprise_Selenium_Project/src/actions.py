from selenium.webdriver.common.by import By


def open_login_page(driver, url):
    driver.get(url)


def perform_login(driver, username, password):
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "username").send_keys(username)

    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys(password)

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


def get_flash_message(driver):
    return driver.find_element(By.ID, "flash").text.strip()