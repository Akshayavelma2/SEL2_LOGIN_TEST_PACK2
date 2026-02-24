from pytest_bdd import scenarios, given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Link the feature file
scenarios("orangehrm_login.feature")


@given("the user is on the OrangeHRM login page")
def open_login_page():
    global driver
    
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    driver.get("https://opensource-demo.orangehrmlive.com/")

    WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )


# ------------------ VALID LOGIN ------------------

@when("they enter valid OrangeHRM credentials")
def enter_valid_credentials():
    driver.find_element(By.NAME, "username").clear()
    driver.find_element(By.NAME, "username").send_keys("Admin")

    driver.find_element(By.NAME, "password").clear()
    driver.find_element(By.NAME, "password").send_keys("admin123")

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


@then("they should see the OrangeHRM dashboard")
def verify_dashboard():
    dashboard = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h6[text()='Dashboard']")
        )
    )

    assert dashboard.is_displayed()
    driver.quit()


# ------------------ INVALID LOGIN ------------------

@when("they enter invalid OrangeHRM credentials")
def enter_invalid_credentials():
    driver.find_element(By.NAME, "username").clear()
    driver.find_element(By.NAME, "username").send_keys("wronguser")

    driver.find_element(By.NAME, "password").clear()
    driver.find_element(By.NAME, "password").send_keys("wrongpass")

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


@then("they should see an error message")
def verify_error_message():
    error = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//p[text()='Invalid credentials']")
        )
    )

    assert error.is_displayed()
    driver.quit()


# ------------------ EMPTY LOGIN ------------------

@when("they click the login button without entering credentials")
def click_login_without_credentials():
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


@then("they should see required field validation messages")
def verify_required_field_messages():
    errors = WebDriverWait(driver, 15).until(
        EC.visibility_of_all_elements_located(
            (By.XPATH, "//span[text()='Required']")
        )
    )

    # Username & Password should both show "Required"
    assert len(errors) >= 2
    driver.quit()