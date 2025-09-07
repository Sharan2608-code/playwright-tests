from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser= p.chromium.launch(headless=False, slow_mo=500)
    context1= browser.new_context()
    page1= context1.new_page()
    page1.goto("https://the-internet.herokuapp.com/checkboxes")

    checkbox1=page1.locator("#checkboxes input").nth(0)
    checkbox1.check()
    assert checkbox1.is_checked()
    print("checkbox1 is checked")

    checkbox2=page1.locator("#checkboxes input").nth(1)
    checkbox2.uncheck()
    assert checkbox2.is_checked()==False
    print("checkbox2 is unchecked")


    
    page1.pause()