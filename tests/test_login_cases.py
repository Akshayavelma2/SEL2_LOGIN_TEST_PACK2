from pages.login_page import LoginPage


# 1️⃣ Valid Login
def test_login_valid(driver):
    page = LoginPage(driver)
    page.open()
    page.login("tomsmith", "SuperSecretPassword!")
    assert "secure" in driver.current_url


# 2️⃣ Invalid Password
def test_login_invalid_password(driver):
    page = LoginPage(driver)
    page.open()
    page.login("tomsmith", "wrongpassword")
    assert "invalid" in page.get_message().lower()


# 3️⃣ Invalid Username
def test_login_invalid_username(driver):
    page = LoginPage(driver)
    page.open()
    page.login("wronguser", "SuperSecretPassword!")
    assert "invalid" in page.get_message().lower()


# 4️⃣ Empty Fields
def test_login_empty_fields(driver):
    page = LoginPage(driver)
    page.open()
    page.login("", "")
    assert "invalid" in page.get_message().lower()


# 5️⃣ Logout Test
def test_logout(driver):
    page = LoginPage(driver)
    page.open()
    page.login("tomsmith", "SuperSecretPassword!")
    page.logout()
    assert "login" in driver.current_url