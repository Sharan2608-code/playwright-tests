from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:    
    browser=p.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.goto("https://the-internet.herokuapp.com/login")

    page.fill("input[name='username']","tomsmith")
    page.fill("input[name='password']","SuperSecretPassword!")

    page.click("button[type='submit']")
    expect(page.locator("div.example h2")).to_have_text("Secure Area")  

    print("challange completed successfully")
    page.pause()