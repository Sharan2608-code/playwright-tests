from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False, slow_mo=500)

    context=browser.new_context()
    page=context.new_page()

    print("opening login page")

    page.goto("https://the-internet.herokuapp.com/login")

    username_count=page.locator("#username").count()

    password_count=page.locator("#password").count()

    assert username_count > 0 and password_count > 0, "login filelds not found"

    print("credentials fields found")

    page.fill("#username","tomsmith")

    page.fill("#password","SuperSecretPassword!")

    print("submitting form")

    try:
        page.click("button[type='submit']", timeout=5000)
    except Exception as e:
        print(f"failed to cilck submit btn:{e}")

    try:
        page.wait_for_url("**/secure", timeout=5000)
        print("login successful")
    except Exception as e:
        print(f"login failed:{e}")

    page.pause()




