import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from utils.driver_factory import get_driver


@pytest.fixture(scope="function")
def driver():
    screenshots_path = os.path.join("reports", "screenshots")

    # If a file exists with same name, remove it
    if os.path.isfile(screenshots_path):
        os.remove(screenshots_path)

    os.makedirs(screenshots_path, exist_ok=True)

    driver = get_driver()
    yield driver
    driver.quit()