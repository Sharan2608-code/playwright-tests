from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False, slow_mo=500)
    page=browser.new_page()
    page.goto("https://www.saucedemo.com/")
    page.fill("input[data-test='username']","standard_user")
    page.fill("input[data-test='password']","secret_sauce")
    page.click("input[data-test='login-button']")

    page.get_by_text("Sauce Labs Backpack").click()
    page.get_by_role("button",name="Add to cart").click()
    page.go_back()

    page.get_by_text("Sauce Labs Bike Light").click()
    page.get_by_role("button",name="Add to cart").click()
    page.go_back()

    page.wait_for_selector("[data-test='shopping-cart-link']")
    page.click("[data-test='shopping-cart-link']")

    # Verify items
    cart_items = page.locator(".inventory_item_name").all_text_contents()
    print("Cart Items:", cart_items)

    if "Sauce Labs Backpack" in cart_items and "Sauce Labs Bike Light" in cart_items:
        print("✅ Both products are in the cart!")
    else:
        print("❌ Verification failed!")
    
    page.pause()

 