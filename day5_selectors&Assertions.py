from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()
    page.goto("https://www.saucedemo.com/")

    # ----- Correct Login -----
    page.fill("input[data-test='username']", "standard_user")
    page.fill("input[data-test='password']", "secret_sauce")
    page.click("input[data-test='login-button']")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    print("login successfull")

    page.goto("https://www.saucedemo.com/")
    page.fill("input[data-test='username']", "wrong_user")
    page.fill("input[data-test='password']", "wrong_pass")
    page.click("input[data-test='login-button']")

    expect(page.locator("h3[data-test='error']")).to_have_text("Epic sadface: Username and password do not match any user in this service")
    print("login unsuccessfull")
    page.pause()
