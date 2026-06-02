from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    try:
        page.goto("https://quotes.toscrape.com/login")
        page.fill("#username", "testuser") 
        page.fill("#password", "testpassword")
        page.click("input[type='submit']")
        print("✅ Form submitted successfully!")

    except Exception as e:
        print(f"❌ Something went wrong: {e}")

    finally:
        browser.close()
        print("Browser closed!")