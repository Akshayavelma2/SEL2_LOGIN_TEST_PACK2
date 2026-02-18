from selenium.webdriver.common.by import By
from utils.frame_handler import FrameHandler


def test_switch_frames(driver):
    driver.get("https://demo.automationtesting.in/Frames.html")

    frame_handler = FrameHandler(driver)

    # Switch to first frame by index
    frame_handler.switch_to_frame_by_index(0)

    # Perform action inside frame
    driver.find_element(By.TAG_NAME, "input").send_keys("Shravani")

    # Switch back to main page
    frame_handler.switch_to_default()
