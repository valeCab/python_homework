import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

url = "https://owasp.org/www-project-top-ten/"
driver.get(url)
time.sleep(3)

top_10_list = []

try:
    # Target the Top 10 vulnerabilities list items using XPath
    vulnerabilities = driver.find_elements(
        By.XPATH, "//section[@id='sec-main']//li/a[contains(@href, 'A0') or contains(@href, 'A1')]"
    )

    for elem in vulnerabilities[:10]:
        title = elem.text.strip()
        href = elem.get_attribute("href")
        if title:
            top_10_list.append({
                "Vulnerability Title": title,
                "Link": href
            })

finally:
    driver.quit()

# Print results
print("--- OWASP Top 10 Security Risks ---")
for item in top_10_list:
    print(item)

# Save to CSV
df = pd.DataFrame(top_10_list)
df.to_csv("owasp_top_10.csv", index=False)
print("\nSaved output to owasp_top_10.csv.")