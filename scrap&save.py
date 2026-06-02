from playwright.sync_api import sync_playwright
import csv
import json

def scrape_and_save():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            print("🌐 Opening website...")
            page.goto("https://quotes.toscrape.com")
            page.wait_for_load_state("networkidle")

            # Scrape all quotes and authors
            quotes  = page.locator(".text").all()
            authors = page.locator(".author").all()

            print(f"📚 Found {len(quotes)} quotes!")

            # Store data in a list
            data = []
            for i in range(len(quotes)):
                data.append({
                    "quote": quotes[i].inner_text(),
                    "author": authors[i].inner_text()
                })

            # Save to TXT
            with open("quotes.txt", "w", encoding="utf-8") as f:
                for item in data:
                    f.write(f"Quote: {item['quote']}\n")
                    f.write(f"Author: {item['author']}\n")
                    f.write("-" * 50 + "\n")
            print("✅ Saved to quotes.txt!")

            # Save to CSV
            with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Quote", "Author"])
                for item in data:
                    writer.writerow([item["quote"], item["author"]])
            print("✅ Saved to quotes.csv!")

            # Save to JSON
            with open("quotes.json", "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            print("✅ Saved to quotes.json!")

        except Exception as e:
            print(f"❌ Something went wrong: {e}")

        finally:
            browser.close()
            print("🔒 Browser closed!")

scrape_and_save()