import pytest
from src.config import BASE_URL

@pytest.mark.smoke
def test_title(browser):
    browser.get(BASE_URL)
    assert "OrangeHRM" in browser.title
