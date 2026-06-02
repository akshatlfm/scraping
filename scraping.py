from playwright.sync_api import sync_playwright

def scrape_quotes():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            print("🌐 Opening website...")
            page.goto("https://quotes.toscrape.com")
            page.wait_for_load_state("networkidle")

            # Get ALL quotes on the page
            quotes = page.locator(".text").all()
            authors = page.locator(".author").all()

            print(f"\n📚 Found {len(quotes)} quotes!\n")
            print("─" * 50)

            # Loop through all quotes and authors together
            for i, (quote, author) in enumerate(zip(quotes, authors)):
                quote_text = quote.inner_text()
                author_name = author.inner_text()
                print(f"Quote {i+1}:")
                print(f"💬 {quote_text}")
                print(f"✍️  {author_name}")
                print("─" * 50)

        except Exception as e:
            print(f"❌ Something went wrong: {e}")

        finally:
            browser.close()
            print("\n🔒 Browser closed!")

scrape_quotes()