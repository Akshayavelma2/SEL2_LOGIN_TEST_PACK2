import json
import os
from utils.config import OUTPUT_DIR, SUMMARY_JSON_PATH

def write_framework_summary():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    summary = {
        "pagesCreated": ["LoginPage", "DashboardPage"],
        "testsCreated": 3,
        "decoratorUsed": "capture_screenshot_on_fail",
        "reusableHelpers": ["wait_for", "click", "type_text"]
    }

    with open(SUMMARY_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)