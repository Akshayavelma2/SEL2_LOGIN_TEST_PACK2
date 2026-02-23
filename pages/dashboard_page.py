from selenium.webdriver.common.by import By
from utils.decorators import capture_screenshot_on_fail
from utils.helpers import click, wait_for
from utils.logger import get_logger

log = get_logger("DashboardPage")

class DashboardPage:
    HEADER = (By.CSS_SELECTOR, "h2")
    LOGOUT_BTN = (By.CSS_SELECTOR, "a.button.secondary.radius")

    def __init__(self, driver):
        self.driver = driver

    def is_logged_in(self) -> bool:
        try:
            header = wait_for(self.driver, self.HEADER, timeout=5)
            return "Secure Area" in header.text
        except Exception:
            return False

    @capture_screenshot_on_fail
    def logout(self):
        log.info("Logout")
        click(self.driver, self.LOGOUT_BTN)