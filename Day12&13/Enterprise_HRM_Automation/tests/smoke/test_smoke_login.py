import pytest
from src.config import BASE_URL

@pytest.mark.smoke
def test_application_launch(driver):
    # Navigate to the application URL
    driver.get(BASE_URL)

    # Verify that the page title is correct
    assert "OrangeHRM" in driver.title, "Page title does not contain OrangeHRM" 