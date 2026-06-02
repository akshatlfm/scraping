from playwright.sync_api import sync_playwright

def handle_dropdown():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            print("🌐 Opening website...")
            page.goto("https://the-internet.herokuapp.com/dropdown")

            # Method 1: Select by value
            page.select_option("#dropdown", value="1")
            print("✅ Selected Option 1 by value!")
            page.screenshot(path="option1.png")

            # Wait 2 seconds so you can see it
            page.wait_for_timeout(2000)

            # Method 2: Select by label
            page.select_option("#dropdown", label="Option 2")
            print("✅ Selected Option 2 by label!")
            page.screenshot(path="option2.png")

            # Wait 2 seconds so you can see it
            page.wait_for_timeout(2000)

        except Exception as e:
            print(f"❌ Something went wrong: {e}")

        finally:
            browser.close()
            print("🔒 Browser closed!")

handle_dropdown()