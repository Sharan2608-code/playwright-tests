from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page=browser.new_page()
    page.goto("https://www.saucedemo.com/")
    page.fill("input[data-test='username']","standard_user")
    page.fill("input[data-test='password']","secret_sauce")
    page.click("input[data-test='login-button']")
    first_item=page.text_content(".inventory_item_name")
    items=page.locator(".inventory_item_name")
    print("Total items:",items.count())
    print("First product name:", first_item)

    page.pause()