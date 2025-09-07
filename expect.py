from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.saucedemo.com/")

    # Login
    username = page.locator("input[data-test='username']")
    username.fill("standard_user")

    page.fill("input[data-test='password']", "secret_sauce")
    page.click("input[data-test='login-button']")

    expect(page).to_have_title("Swag Labs")
    expect(page.locator(".title")).to_have_text("Products")
    cart_link=page.locator("a[data-test='shopping-cart-link']")
    expect(cart_link).to_be_visible(timeout=10000)
    expect(page.locator(".inventory_item")).to_have_count(6)

    print("assertion passed")

    page.pause()