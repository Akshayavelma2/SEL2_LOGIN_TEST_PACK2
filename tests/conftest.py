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