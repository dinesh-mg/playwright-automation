from playwright.sync_api import sync_playwright

def test_demo_site():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()
        page.goto("https://demo.playwright.dev/todomvc")
        page.fill("input.new-todo", "My first automation test")
        page.press("input.new-todo", "Enter")
        assert page.locator("text=My first automation test").is_visible()
        browser.close()
