from playwright.sync_api import sync_playwright
def fill_practice_form():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        try:
            print("🌐 Opening website...")
            page.goto("https://demoqa.com/automation-practice-form")
            page.wait_for_load_state("networkidle")
            # Step 1: Fill personal details
            print("\n📝 Step 1: Filling personal details...")

            page.fill("#firstName", "Akshat")
            print("✅ First name filled!")

            page.fill("#lastName", "Sharma")
            print("✅ Last name filled!")

            page.fill("#userEmail", "akshat@gmail.com")
            print("✅ Email filled!")
            page.fill("#userNumber", "9876543210")
            print("✅ Mobile number filled!")
            # Step 2: Select gender radio button
            print("\n📝 Step 2: Selecting gender...")
            page.dispatch_event("#gender-radio-1", "click")
            print("✅ Gender selected!")
            # Step 3: Select Subject
            print("\n📝 Step 3: Adding subject...")
            page.fill("#subjectsInput", "Maths")
            page.wait_for_selector(".subjects-auto-complete__option")
            page.click(".subjects-auto-complete__option")
            print("✅ Subject selected!")
            # Step 4: Select hobby checkbox
            print("\n📝 Step 4: Selecting hobby...")
            page.check("input[id='hobbies-checkbox-1']")
            print("✅ Hobby selected!")

            print("\n📝 Uploading picture...")
            page.set_input_files(
                "#uploadPicture",
                r"C:\Users\Akshat\Pictures\Screenshots\Screenshot 2026-05-26 104520.png"
            )
            print("✅ Picture uploaded!")

            # Step 5: Select State dropdown
            print("\n📝 Step 5: Selecting state...")
            page.click("#state")
            page.wait_for_selector("#react-select-3-option-0")
            page.click("#react-select-3-option-0")
            print("✅ State selected!")
            # Step 6: Select City dropdown
            print("\n📝 Step 6: Selecting city...")
            page.click("#city")
            page.wait_for_selector("#react-select-4-option-0")
            page.click("#react-select-4-option-0")
            print("✅ City selected!")
            # Step 7: Submit form
            print("\n🖱️ Submitting form...")
            page.click("#submit")
            page.wait_for_selector(".modal-content")
            print("✅ Form submitted successfully!")
            # Take screenshot of confirmation
            page.screenshot(path="form_submitted.png")
            print("📸 Screenshot saved!")
        except Exception as e:
            page.screenshot(path="form_error.png")
            print(f"❌ Something went wrong: {e}")
        finally:            
            browser.close()



fill_practice_form()