from playwright.sync_api import sync_playwright, expect


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()

    # Go to the demo site
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")

    for _ in range(3):
        page.click("button[onclick='addElement()']")
    
    expect(page.locator(".added-manually")).to_have_count(3)

    page.locator(".added-manually").nth(2).click()

    expect(page.locator(".added-manually")).to_have_count(2)
    
    print("Test completed successfully")

    page.pause()  
