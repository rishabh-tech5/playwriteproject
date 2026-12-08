import pytest
from playwright.sync_api import sync_playwright
from pytest_playwright.pytest_playwright import page


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://automationexercise.com/")
        yield page
        page.close()