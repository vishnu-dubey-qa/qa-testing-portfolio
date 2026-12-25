"""
Starter Playwright Python Test for SauceDemo (https://www.saucedemo.com/)
Author: Vishnu Dubey
Purpose: Basic positive and negative login automation practice.
"""

from playwright.sync_api import sync_playwright, expect


def test_valid_login():
    with sync_playwright() as p:
        # Launch Chromium browser (set headless=False to watch it run)
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # 1. Open the demo e-commerce login page
        page.goto("https://www.saucedemo.com/")

        # 2. Enter valid credentials
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")

        # 3. Verify user reaches the inventory page
        expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
        expect(page.locator(".title")).to_have_text("Products")
        print("PASS: Valid login test succeeded.")

        browser.close()


def test_invalid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # 1. Open the demo e-commerce login page
        page.goto("https://www.saucedemo.com/")

        # 2. Enter invalid password
        page.fill("#user-name", "standard_user")
        page.fill("#password", "wrong_password")
        page.click("#login-button")

        # 3. Verify error message is displayed
        error_box = page.locator("[data-test='error']")
        expect(error_box).to_be_visible()
        expect(error_box).to_contain_text("Username and password do not match")
        print("PASS: Invalid login error validation succeeded.")

        browser.close()


if __name__ == "__main__":
    test_valid_login()
    test_invalid_login()
