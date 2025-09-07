from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()

    # Tab 1
    page1 = context.new_page()
    page1.goto("https://www.saucedemo.com/")
    print("Tab 1 title:", page1.title())

    # Tab 2 (same session as Tab 1)
    page2 = context.new_page()
    page2.goto("https://www.saucedemo.com/")
    print("Tab 2 title:", page2.title())

    
    page2.fill("input[data-test='username']", "standard_user")
    page2.fill("input[data-test='password']", "secret_sauce")
    page2.click("input[data-test='login-button']")

    page2.screenshot(path="context2_after.png")

    # Pause here so you can check both manually
    page2.pause()
    


