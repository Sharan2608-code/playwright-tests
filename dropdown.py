from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser= p.chromium.launch(headless=False, slow_mo=500)
    context1= browser.new_context()
    page1= context1.new_page()
    page1.goto("https://the-internet.herokuapp.com/dropdown")
    dropdown=page1.locator("#dropdown")

    #dropdown.select_option("1")
    #dropdown.select_option(label="Option 2")
    dropdown.select_option(index=2)
    page1.pause()