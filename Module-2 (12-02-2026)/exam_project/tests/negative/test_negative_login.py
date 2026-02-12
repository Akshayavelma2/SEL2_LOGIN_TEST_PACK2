import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.actions.login_actions import login

@pytest.mark.negative
@pytest.mark.parametrize("username,password", [
    ("Admin", "wrong123"),
    ("wrong", "admin123"),
    ("test", "test")
])
def test_invalid_login(browser, username, password):
    login(browser, username, password)

    wait = WebDriverWait(browser, 10)
    error = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[@role='alert']//p")
        )
    )

    assert "Invalid" in error.text
