"""
import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture
def browser(scope="session"):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser  # yield is used to return the browser instance to the test functions
        browser.close()
        
@pytest.fixture
def page(browser):
        page = browser.new_page()
        yield page
        page.close()
"""

