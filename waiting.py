from playwright.sync_api import sync_playwright

def waiting_strategies():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            # Strategy 2: Wait for page to load
            print("🌐 Opening website...")
            page.goto("https://practicetestautomation.com/practice-test-login/")
            page.wait_for_load_state("networkidle")
            print("✅ Page fully loaded!")

            # Strategy 1: Wait for element to appear
            page.wait_for_selector("#username")
            print("✅ Username field is ready!")

            # Fill the form
            page.fill("#username", "student")
            page.fill("#password", "Password123")
            page.click("#submit")

            # Strategy 4: Wait for URL to change
            page.wait_for_url("**/logged-in-successfully/**")
            print("✅ URL changed - Login successful!")

            # Strategy 1 again: Wait for success element
            page.wait_for_selector(".post-title")
            print("✅ Success message appeared!")

            page.screenshot(path="waiting_demo.png")

        except Exception as e:
            print(f"❌ Something went wrong: {e}")

        finally:
            browser.close()
            print("🔒 Browser closed!")

waiting_strategies()