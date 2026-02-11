from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def get_sidebar_menu_items(driver):
    wait = WebDriverWait(driver, 20)
    wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR,"ul.oxd-main-menu li")))
    # Locate the sidebar menu items and return 
    # their text as a list
    sidebar_menu_items = driver.find_elements(By.CSS_SELECTOR, "ul.oxd-main-menu li")  
    # Adjust the selector as needed
    return sidebar_menu_items



def get_dashboard_header(driver):
    wait = WebDriverWait(driver, 20)
    wait.until(
        EC.presence_of_element_located(
            (By.TAG_NAME,"h6")))
    header_element = driver.find_element(By.TAG_NAME, "h6")
    return header_element.text

def click_menu_item_by_name(driver, menu_name):
    wait = WebDriverWait(driver, 20)
    menu_items = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR,
             "ul.oxd-main-menu li")))
    for item in menu_items:
        if item.text.strip() == menu_name:
            item.click()
            return True
    raise Exception(
        f"Menu item '{menu_name}' not found")
    return False