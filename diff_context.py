from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)

    # Context 1 → User A
    context1 = browser.new_context()
    page1 = context1.new_page()
    page1.goto("https://www.saucedemo.com/")
    page1.screenshot(path="userA.png")

    # Context 2 → User B (isolated session)
    context2 = browser.new_context()
    page2 = context2.new_page()
    page2.goto("https://www.saucedemo.com/")
    page2.screenshot(path="userB.png")

    browser.close()
