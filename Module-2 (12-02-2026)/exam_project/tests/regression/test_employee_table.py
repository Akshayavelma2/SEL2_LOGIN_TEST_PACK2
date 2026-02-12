import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
@pytest.mark.regression
def test_employee_table_validation(logged_in_browser):
    browser = logged_in_browser
    wait = WebDriverWait(browser, 10)
    # Click PIM
    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//span[normalize-space()='PIM']")
    )).click()
    # Wait for employee table rows
    rows = wait.until(EC.presence_of_all_elements_located(
        (By.XPATH, "//div[@class='oxd-table-body']//div[@role='row']")
    ))
    assert len(rows) > 0, "No employee records found"
    employee_names = []
    for row in rows:
        name = row.find_element(
            By.XPATH, ".//div[@role='cell'][2]"
        ).text.strip()
        assert name != "", "Employee name is empty"
        employee_names.append(name)
    print("Total Employees:", len(employee_names))
