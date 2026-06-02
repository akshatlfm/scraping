from playwright.sync_api import sync_playwright
import csv
import json

def scrape_all_pages():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Store ALL data from ALL pages
        all_data = []

        try:
            # Loop through all 10 pages
            for page_num in range(1, 11):
                print(f"\n📄 Scraping page {page_num}...")

                # Go to each page using the URL pattern
                page.goto(f"https://quotes.toscrape.com/page/{page_num}/")
                page.wait_for_load_state("networkidle")

                # Scrape quotes and authors
                quotes  = page.locator(".text").all()
                authors = page.locator(".author").all()

                print(f"✅ Found {len(quotes)} quotes on page {page_num}")

                # Add to our main list
                for i in range(len(quotes)):
                    all_data.append({
                        "page"  : page_num,
                        "quote" : quotes[i].inner_text(),
                        "author": authors[i].inner_text()
                    })

            print(f"\n🎉 Total quotes scraped: {len(all_data)}")

            # Save to CSV
            with open("all_quotes.csv", "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Page", "Quote", "Author"])
                for item in all_data:
                    writer.writerow([item["page"], item["quote"], item["author"]])
            print("✅ Saved to all_quotes.csv!")

            # Save to JSON
            with open("all_quotes.json", "w", encoding="utf-8") as f:
                json.dump(all_data, f, indent=4, ensure_ascii=False)
            print("✅ Saved to all_quotes.json!")

        except Exception as e:
            print(f"❌ Something went wrong: {e}")

        finally:
            browser.close()
            print("\n🔒 Browser closed!")

scrape_all_pages()