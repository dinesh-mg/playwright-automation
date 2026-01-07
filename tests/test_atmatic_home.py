from playwright.sync_api import Page, expect


def test_book_demo_navigation(page: Page):
    # Step 1: Open Atmatic homepage
    page.goto("https://atmatic.ai")

    # Step 2: Click any element that contains 'Demo'
    demo_button = page.get_by_text("Demo", exact=False).first
    demo_button.click()

    # Step 3: Verify page URL changed (navigation happened)
    expect(page).not_to_have_url("https://atmatic.ai/")
