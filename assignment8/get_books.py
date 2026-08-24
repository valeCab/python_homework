import time
import json
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Task 3: Initialize Chrome Webdriver
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

url = "https://durhamcounty.bibliocommons.com/v2/search?query=learning%20spanish&searchType=smart"
driver.get(url)

# Wait for dynamic React content to load
time.sleep(5)

results = []

try:
    # all search result list items
    book_items = driver.find_elements(By.XPATH, "//li[contains(@class, 'cp-search-result-item')]")
    print(f"Task 3: Found {len(book_items)} items on page 1.")

    for item in book_items:
        # Extract Title
        try:
            title_elem = item.find_element(By.XPATH, ".//*[contains(@class, 'cp-title')]")
            title = title_elem.text.strip()
        except Exception:
            title = "N/A"

        # Extract Authors
        try:
            author_elems = item.find_elements(By.XPATH, ".//*[contains(@class, 'author-link')]")
            authors = [a.text.strip() for a in author_elems if a.text.strip()]
            author_str = "; ".join(authors) if authors else "N/A"
        except Exception:
            author_str = "N/A"

        # Extract Format and Year
        try:
            format_elem = item.find_element(
                By.XPATH, 
                ".//*[contains(@class, 'cp-format-chooser') or contains(@class, 'manifestation-info')]"
            )
            format_year = format_elem.text.replace("\n", " ").strip()
        except Exception:
            format_year = "N/A"

        # Store dictionary
        results.append({
            "Title": title,
            "Author": author_str,
            "Format-Year": format_year
        })

finally:
    driver.quit()

# DataFrame & Print
df = pd.DataFrame(results)
print("\n--- Extracted Data ---")
print(df)

# Task 4: Write outputs to CSV and JSON
df.to_csv("get_books.csv", index=False)

with open("get_books.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("\nFiles 'get_books.csv' and 'get_books.json' saved successfully.")