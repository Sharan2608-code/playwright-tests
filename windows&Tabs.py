from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()

    # Go to the demo site
    page.goto("https://the-internet.herokuapp.com/windows")

    with context.expect_page() as new_page_info:
        page.click("a[href='/windows/new']")
    new_page=new_page_info.value

    print("New page URL:", new_page.url)
    print("New page title:", new_page.title())  

    print("Original page URL:", page.url)   
    print("Original page title:", page.title()) 

    print("new tab text", new_page.locator("h3").text_content())
    print("original tab text", page.locator("h3").text_content())   
    
    time.sleep(3)

    new_page.close()

    page.pause()
