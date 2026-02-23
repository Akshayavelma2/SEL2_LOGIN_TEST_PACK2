from selenium.webdriver.common.by import By
<<<<<<< HEAD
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
=======
from utils.helpers import click, type_text, get_text

class LoginPage:

    URL = "https://the-internet.herokuapp.com/login"

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    MESSAGE = (By.ID, "flash")
    LOGOUT_BTN = (By.CSS_SELECTOR, "a.button.secondary.radius")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def login(self, username, password):
        type_text(self.driver, *self.USERNAME, username)
        type_text(self.driver, *self.PASSWORD, password)
        click(self.driver, *self.LOGIN_BTN)

    def logout(self):
        click(self.driver, *self.LOGOUT_BTN)

    def get_message(self):
        return get_text(self.driver, *self.MESSAGE)
        
>>>>>>> 83a873ad0fc72a20751628560b3fe16c2df3fb66
