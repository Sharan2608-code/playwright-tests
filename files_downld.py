from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False,slow_mo=500)
    context=browser.new_context(accept_downloads=True)
    page=context.new_page()

    page.goto("https://the-internet.herokuapp.com/download")
    with page.expect_download() as download_info:
        page.click("a[href='download/some-file.txt']")
    download=download_info.value

    download.save_as("C:/Users/Admin/Desktop/downloaded.txt") 
    print("saved as:  ",download.path())
    page.pause()    
