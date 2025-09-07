from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()

    # Navigate to DemoQA Radio Button page
    page.goto("https://demoqa.com/radio-button")

    # Select "Yes" radio button
    page.locator("label[for='yesRadio']").click()
    assert page.locator("#yesRadio").is_checked()
    print("✅ 'Yes' radio button is selected")

    # Select "Impressive" radio button
    page.locator("label[for='impressiveRadio']").click()
    assert page.locator("#impressiveRadio").is_checked()
    print("✅ 'Impressive' radio button is selected")

    # The "No" button is disabled, we can verify that
    assert page.locator("#noRadio").is_disabled()
    print("⚠️ 'No' radio button is disabled")

    page.pause()
