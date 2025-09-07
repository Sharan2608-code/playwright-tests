from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()

    # Navigate to alerts demo page
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # -------------------------
    # 1. Handle JavaScript Alert
    # -------------------------
    def handle_alert(dialog):
        print("ALERT message:", dialog.message)
        dialog.accept()

    page.on("dialog", handle_alert)
    page.click("button[onclick='jsAlert()']")

    # -------------------------
    # 2. Handle JavaScript Confirm
    # -------------------------
    def handle_confirm(dialog):
        print("CONFIRM message:", dialog.message)
        dialog.dismiss()   # try dialog.accept() also
    page.on("dialog", handle_confirm)
    page.click("button[onclick='jsConfirm()']")

    # -------------------------
    # 3. Handle JavaScript Prompt
    # -------------------------
    def handle_prompt(dialog):
        print("PROMPT message:", dialog.message)
        dialog.accept("Playwright User")  # send text
    page.on("dialog", handle_prompt)
    page.click("button[onclick='jsPrompt()']")

    page.pause()  # keep browser open for checking

    browser.close()


with sync_playwright() as playwright:
    run(playwright)
