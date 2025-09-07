from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://the-internet.herokuapp.com/iframe")

    # Switch to iframe
    frame = page.frame("mce_0_ifr")

    # Interact inside frame
    editor = frame.locator("body#tinymce")
    editor.click()
    editor.type("Day 13 - Frames in Playwright!")

    page.pause()
    browser.close()
