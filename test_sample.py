import os

import pytest
from playwright.sync_api import expect


def login(page):
    page.get_by_role("link", name="Signup / Login").click()
    page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address").fill("rishabh@gmail.com")
    page.get_by_role("textbox", name="Password").fill("Rishabh@2026")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Logged in as Rishabh")).to_be_visible()

def test_login(page):
    login(page)

def test_login_view_product_and_checkout(page):
    login(page)

    page.get_by_role("link", name="Products").click()
    page.get_by_role("link", name="View Product").first.click()
    page.get_by_role("button", name="Add to cart").click()
    page.get_by_role("button", name="Continue Shopping").click()
    page.get_by_role("link", name="Cart").click()
    page.get_by_text("Proceed To Checkout").click()

    expect(page.get_by_text("Address Details")).to_be_visible()