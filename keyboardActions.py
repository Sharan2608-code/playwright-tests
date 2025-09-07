from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://the-internet.herokuapp.com/key_presses")

    # Locate input box
    input_box = page.locator("input")

    # Type text
    input_box.type("Hello Playwright")

    # Select all text (Ctrl+A) inside the box
    input_box.press("Control+A")

    # Cut the text (Ctrl+X)
    input_box.press("Control+X")

    # Paste it back (Ctrl+V)
    input_box.press("Control+V")

    page.pause()
    browser.close()
