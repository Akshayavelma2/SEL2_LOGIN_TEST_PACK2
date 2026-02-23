import os
import functools
from datetime import datetime
from utils.config import SCREENSHOTS_DIR

def capture_screenshot_on_fail(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except Exception as e:
            os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

            driver = None
            for a in args:
                if hasattr(a, "save_screenshot"):
                    driver = a
                    break
                if hasattr(a, "driver") and hasattr(a.driver, "save_screenshot"):
                    driver = a.driver
                    break

            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = os.path.join(SCREENSHOTS_DIR, f"FAIL_{fn.__name__}_{ts}.png")

            if driver:
                driver.save_screenshot(path)

            raise e
    return wrapper