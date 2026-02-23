from selenium.webdriver.common.by import By
from utils.decorators import capture_screenshot_on_fail
from utils.helpers import click, type_text, wait_for
from utils.logger import get_logger

log = get_logger("LoginPage")

class LoginPage:
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH = (By.ID, "flash")

    def __init__(self, driver, base_url: str):
        self.driver = driver
        self.base_url = base_url

    @capture_screenshot_on_fail
    def open(self):
        url = f"{self.base_url}/login"
        log.info(f"Open: {url}")
        self.driver.get(url)

    @capture_screenshot_on_fail
    def login(self, username: str, password: str):
        log.info("Login attempt")
        type_text(self.driver, self.USERNAME, username)
        type_text(self.driver, self.PASSWORD, password)
        click(self.driver, self.LOGIN_BTN)

    def get_flash_message(self) -> str:
        try:
            el = wait_for(self.driver, self.FLASH, timeout=5)
            return el.text.strip()
        except Exception:
            return ""