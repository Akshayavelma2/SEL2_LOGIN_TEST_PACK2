from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchFrameException


class FrameHandler:

    def __init__(self, driver):
        self.driver = driver

    def switch_to_frame_by_index(self, index: int):
        try:
            self.driver.switch_to.frame(index)
            print(f"Switched to frame with index {index}")
        except NoSuchFrameException:
            print(f"No frame found at index {index}")

    def switch_to_frame_by_name(self, name: str):
        try:
            self.driver.switch_to.frame(name)
            print(f"Switched to frame with name {name}")
        except NoSuchFrameException:
            print(f"No frame found with name {name}")

    def switch_to_frame_by_element(self, locator_type, locator_value):
        try:
            frame_element = self.driver.find_element(locator_type, locator_value)
            self.driver.switch_to.frame(frame_element)
            print("Switched to frame using WebElement")
        except Exception as e:
            print(f"Error switching to frame: {e}")

    def switch_to_default(self):
        self.driver.switch_to.default_content()
        print("Switched back to default content")
