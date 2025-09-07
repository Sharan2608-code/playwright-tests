from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser= p.chromium.launch(headless=False, slow_mo=500)
    context1= browser.new_context()
    page1= context1.new_page()
    page1.goto("https://www.saucedemo.com/")

    page1.fill("input[data-test='username']", "standard_user")
    page1.fill("input[data-test='password']", "secret_sauce")
    page1.click("input[data-test='login-button']")


    products = page1.locator(".inventory_item")
    product_count = products.count()
    assert product_count == 6, f"Expected 6 products, but found {product_count}"
    print("✅ Verified 6 products are listed!")

    products.first.click()
    page1.click("button[data-test='add-to-cart-sauce-labs-backpack']")

    page1.click("a[data-test='shopping-cart-link']")



    cart_item=page1.locator(".inventory_item_name").all_text_contents()

    assert "Sauce Labs Backpack" in cart_item, "item not founf!!!"
    print("verified item is added to the cart")

    page1.pause()

