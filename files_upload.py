from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False,slow_mo=500)
    context=browser.new_context()
    page=context.new_page()
    page.goto("https://the-internet.herokuapp.com/upload")

    page.set_input_files("input#file-upload","C:/Users/Admin/Desktop/sample.txt")
    page.click("input#file-submit")

    uploaded_file=page.text_content("div#uploaded-files")
    print("Uploaded file name is:",uploaded_file)

    page.pause() 
