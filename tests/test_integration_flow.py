from playwright.sync_api import Page, expect


def test_integration_flow(page: Page):
    # Step 1: Open integration catalog (demo site)
    page.goto("https://www.saucedemo.com/")

    # Step 2: Login (like platform authentication)
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    # Step 3: Select an integration (product)
    page.get_by_text("Sauce Labs Backpack").click()

    # Step 4: Verify integration configuration page
    integration_title = page.locator(".inventory_details_name")
    expect(integration_title).to_have_text("Sauce Labs Backpack")

    # Step 5: Perform connect action
    page.click("button:has-text('Add to cart')")

    # Step 6: Verify connection success (cart badge)
    cart_badge = page.locator(".shopping_cart_badge")
    expect(cart_badge).to_have_text("1")
