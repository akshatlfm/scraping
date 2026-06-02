from playwright.sync_api import sync_playwright

def login_to_website():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            print("🌐 Opening website...")
            page.goto("https://practicetestautomation.com/practice-test-login/")
            
            # Screenshot BEFORE login
            page.screenshot(path="before_login.png")
            print("📸 Screenshot taken before login!")

            print("✍️ Filling credentials...")
            page.fill("#username", "student")
            page.fill("#password", "Password123")
            page.click("#submit")
            page.wait_for_load_state("networkidle")

            # Screenshot AFTER login
            page.screenshot(path="after_login.png")
            print("📸 Screenshot taken after login!")

            url_before = "practicetestautomation.com/practice-test-login"
            if url_before not in page.url:
                print("✅ Login Successful!")
            else:
                print("❌ Login Failed!")

        except Exception as e:
            # Screenshot when ERROR occurs
            page.screenshot(path="error_screenshot.png")
            print(f"❌ Something went wrong: {e}")

        finally:
            browser.close()
            print("🔒 Browser closed!")

login_to_website()