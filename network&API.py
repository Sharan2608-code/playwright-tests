from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # Intercept all network requests and print URL
    def log_request(route, request):
        print("Request URL:", request.url)
        route.continue_()  # Proceed with the request

    page.route("**/*", log_request)  # Match all requests

    page.goto("https://the-internet.herokuapp.com/status_codes/200")
    page.pause()
