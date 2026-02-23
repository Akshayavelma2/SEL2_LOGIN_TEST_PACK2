from selenium.webdriver.common.by import By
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
        