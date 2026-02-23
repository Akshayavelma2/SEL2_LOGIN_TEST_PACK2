<<<<<<< HEAD
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from utils.config import BASE_URL, OUTPUT_DIR
from utils.summary_writer import write_framework_summary

@pytest.fixture(scope="session", autouse=True)
def create_output_files():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_framework_summary()

@pytest.fixture()
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    drv = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    drv.base_url = BASE_URL
    yield drv
    drv.quit()
=======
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
>>>>>>> 83a873ad0fc72a20751628560b3fe16c2df3fb66
