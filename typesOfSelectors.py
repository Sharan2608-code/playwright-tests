from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()
    page.goto("https://www.saucedemo.com/")

    # login
    page.fill("input[data-test='username']", "standard_user")
    page.fill("input[data-test='password']", "secret_sauce")
    page.click("input[data-test='login-button']")

    # wait until inventory loads
    page.wait_for_selector(".inventory_item_name")

    # css
    first_item = page.locator(".inventory_item_name").nth(0).text_content()
    print("first item using css:", first_item)

    # text
    item_by_text = page.get_by_text("Sauce Labs Backpack").text_content()
    print("item using text:", item_by_text)

    # role (choose first "Add to cart" button)
    add_to_cart_button = page.get_by_role("button", name="Add to cart").nth(0)
    print("button text:", add_to_cart_button.text_content())

    # id / test-id
    cart_button = page.get_by_test_id("shopping-cart-link")
    print("cart button visible?", cart_button.is_visible())

    page.pause()

