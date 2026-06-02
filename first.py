from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # opens visible browser
    page = browser.new_page()                     # opens a new tab
    page.goto("https://books.toscrape.com")       # goes to this website
    
    input("Press Enter to close the browser...")  # keeps browser open
    
    browser.close()                               # closes browser