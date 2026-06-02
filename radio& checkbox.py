from playwright.sync_api import sync_playwright

def handle_checkboxes():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            print("🌐 Opening website...")
            page.goto("https://the-internet.herokuapp.com/checkboxes")

            # First checkbox
            checkbox1 = page.locator("input[type='checkbox']").nth(0)
            
            # Second checkbox
            checkbox2 = page.locator("input[type='checkbox']").nth(1)

            # Check checkbox 1
            checkbox1.check()
            print("✅ Checkbox 1 checked!")
            page.wait_for_timeout(5000)

            # Verify if checkbox 1 is checked
            is_checked = checkbox1.is_checked()
            print(f"Is checkbox 1 checked? {is_checked}")

            # Uncheck checkbox 2
            checkbox2.uncheck()
            print("❌ Checkbox 2 unchecked!")
            page.wait_for_timeout(5000)

            # Verify if checkbox 2 is checked
            is_checked2 = checkbox2.is_checked()
            print(f"Is checkbox 2 checked? {is_checked2}")

            page.screenshot(path="checkboxes.png")

        except Exception as e:
            print(f"❌ Something went wrong: {e}")

        finally:
            browser.close()
            print("🔒 Browser closed!")

handle_checkboxes()