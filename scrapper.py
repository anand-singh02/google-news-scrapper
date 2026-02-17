import time
import csv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import xml.etree.ElementTree as ET

RSS_URL = "https://news.google.com/rss/search?q=reliance&hl=en-IN&gl=IN&ceid=IN:en"
CSV_FILE = "google_news_reliance.csv"

options = Options()
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(options=options)

# Open RSS feed using Selenium
driver.get(RSS_URL)
time.sleep(2)

# Get XML content
xml_data = driver.page_source
driver.quit()

# Parse XML
root = ET.fromstring(xml_data)

results = []

for item in root.findall(".//item"):
    title = item.find("title").text
    link = item.find("link").text
    results.append([title, link])

# Save to CSV
with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "Link"])
    writer.writerows(results)

print(f"✅ Saved {len(results)} articles to {CSV_FILE}")