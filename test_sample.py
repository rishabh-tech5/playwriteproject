import os
from playwright.sync_api import expect
# def login(page):
#     page.get_by_role("link", name="Signup / Login").click()
#     page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address").fill("rishabh@gmail.com")
#     page.get_by_role("textbox", name="Password").fill("Rishabh@2026")
#     page.get_by_role("button", name="Login").click()
#     expect(page.get_by_text("Logged in as Rishabh")).to_be_visible()

def login(page):

    page.goto(
        "https://automationexercise.com/login",
        wait_until="domcontentloaded",
        timeout=60000
    )

    login_form = page.locator("form").filter(
        has_text="Login"
    )

    email = login_form.get_by_placeholder("Email Address")
    password = login_form.get_by_placeholder("Password")
    login_button = login_form.get_by_role(
        "button", name="Login", exact=True
    )

    expect(email).to_be_visible(timeout=30000)

    email.fill(os.environ["TEST_EMAIL"])
    password.fill(os.environ["TEST_PASSWORD"])

    login_button.click()

    expect(
        page.get_by_text("Logged in as Rishabh")
    ).to_be_visible(timeout=30000)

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