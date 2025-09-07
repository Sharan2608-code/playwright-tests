from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo=500)
    page = browser.new_page()
    page.goto("https://www.saucedemo.com/")

    # ----- Correct Login -----
    page.fill("input[data-test='username']","standard_user")
    page.fill("input[data-test='password']","secret_sauce")
    page.click("input[data-test='login-button']")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    products=page.locator(".inventory_item")
    product_count=products.count()
    print(f"Number of products: {product_count}")

    assert product_count==6, f"Expected 6 products, but found {product_count}"
    print("✅ Verified 6 products are listed!")

    for i in range(product_count):
     print("-", products.nth(i).text_content())
