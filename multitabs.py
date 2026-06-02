from playwright.sync_api import sync_playwright

def handle_auto_popup():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            print("🌐 Opening website...")
            page.goto("https://the-internet.herokuapp.com/windows")
            page.wait_for_load_state("networkidle")

            print("🖱️ Clicking link that opens new tab...")

            # Watch for new tab WHILE clicking
            with page.expect_popup() as popup_info:
                page.click("a[href='/windows/new']")

            # Grab the new tab
            new_tab = popup_info.value
            new_tab.wait_for_load_state("networkidle")

            print(f"✅ New tab opened!")
            print(f"🔗 New tab URL: {new_tab.url}")

            # Read content from new tab
            content = new_tab.inner_text("h3")
            print(f"📄 New tab content: {content}")

            # Go back and work on original tab
            print(f"\n🔄 Back on original tab...")
            original_content = page.inner_text("h3")
            print(f"📄 Original tab content: {original_content}")

            # Close new tab
            new_tab.close()
            print("❌ New tab closed!")

        except Exception as e:
            print(f"❌ Something went wrong: {e}")

        finally:
            browser.close()
            print("🔒 Browser closed!")

handle_auto_popup()