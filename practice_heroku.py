from playwright.sync_api import sync_playwright

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            page.goto("https://the-internet.herokuapp.com/login")

            page.wait_for_load_state("networkidle") 

            page.locator("#username").fill("tomsmith")
            page.locator("#password").fill("SuperSecretPassword!")

            page.locator("button[type='submit']").click()

            page.wait_for_url("**/secure")
            page.wait_for_load_state("networkidle")

            print("Login completed successfully.")

            page.wait_for_timeout(3000)

        except Exception as e:
            print(f"Test failed: {e}")

        finally:
            browser.close()


test_login()
