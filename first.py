from playwright.sync_api import sync_playwright

def run(playwright):
    edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    browser = playwright.chromium.launch(headless=False, slow_mo=500, executable_path=edge_path)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://playwright.dev/")
    print("Page title:", page.title())
    try:
        page.screenshot(path="screenshot.png")
        print("Screenshot taken successfully.")
    except Exception as e:
        print("Error taking screenshot:", e)
    browser.close()

with sync_playwright() as playwright:
    run(playwright)