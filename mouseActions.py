from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False, slow_mo=500)
    context=browser.new_context()
    page=context.new_page()

    page.goto("https://demoqa.com/buttons")

    page.hover("button#doubleClickBtn")

    page.dblclick("button#doubleClickBtn")

    page.click("button#rightClickBtn",button="right")

    page.locator("//button[text()='Click Me']").click()

    print("Mouse actions performed successfully")   

    page.pause()
    


