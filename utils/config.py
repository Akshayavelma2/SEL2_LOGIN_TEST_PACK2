import os

BASE_URL = os.getenv("BASE_URL", "https://the-internet.herokuapp.com")
BROWSER = os.getenv("BROWSER", "chrome")

OUTPUT_DIR = os.path.join(os.getcwd(), "output")
SCREENSHOTS_DIR = os.path.join(OUTPUT_DIR, "screenshots")
LOGS_DIR = os.path.join(OUTPUT_DIR, "logs")
SUMMARY_JSON_PATH = os.path.join(OUTPUT_DIR, "framework_summary.json")