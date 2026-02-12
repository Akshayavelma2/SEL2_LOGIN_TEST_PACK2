from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

def get_sidebar_menu_items(driver):
    logging.info("This is dashboard_actions")
    wait = WebDriverWait(driver, 40)

    sidebar_menu_items = wait.until(
        EC.visibility_of_all_elements_located(
            (By.CSS_SELECTOR, "ul.oxd-main-menu li")
        )
    )

    return sidebar_menu_items


def get_dashboard_header(driver):
    logging.info("This is dashboard_actions2")
    wait = WebDriverWait(driver, 40)

    header_element = wait.until(
        EC.visibility_of_element_located(
            (By.TAG_NAME, "h6")
        )
    )

    return header_element.text

def click_menu_item_by_name(driver, menu_name):
    wait = WebDriverWait(driver, 20)

    menu_items = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "ul.oxd-main-menu li a")
        )
    )

    for item in menu_items:
        if item.text.strip() == menu_name:
            driver.execute_script("arguments[0].click();", item)

            # Wait for header to be visible after click
            wait.until(
                EC.visibility_of_element_located((By.TAG_NAME, "h6"))
            )

            return True

    return False