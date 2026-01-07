from playwright.sync_api import Page, expect


def test_single_product_page(page: Page):
    # Step 1: Open demo site
    page.goto("https://www.saucedemo.com/")

    # Step 2: Login
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    # Step 3: Click on one product
    product_name = "Sauce Labs Backpack"
    page.get_by_text(product_name).click()

    # Step 4: Verify product detail page loaded
    product_title = page.locator(".inventory_details_name")
    expect(product_title).to_have_text(product_name)
