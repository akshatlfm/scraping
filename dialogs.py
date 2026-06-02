from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    def handle_dialog(dialog):
        print(dialog.message)   # "I am a JS Alert"
        dialog.accept()

    # register listener BEFORE triggering the alert
    page.on("dialog", handle_dialog)

    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    page.click("text=Click for JS Alert")

    browser.close()