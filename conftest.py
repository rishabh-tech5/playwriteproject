import pytest


@pytest.fixture
def page(browser):
    """Open the application for each test using pytest-playwright's selected browser."""
    page = browser.new_page()
    page.goto("https://automationexercise.com/")
    yield page
    page.close()