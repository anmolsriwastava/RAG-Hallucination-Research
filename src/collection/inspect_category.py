import csv
from pathlib import Path
from urllib.parse import urljoin

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://support.stripe.com/topics/payments"
OUTPUT = Path("data/metadata/articles.csv")

driver = webdriver.Chrome()

articles = {}

try:
    driver.get(URL)

    wait = WebDriverWait(driver, 20)

    wait.until(
        lambda d: d.execute_script(
            "return document.readyState"
        ) == "complete"
    )

    wait.until(
        lambda d: len(d.find_elements(By.CSS_SELECTOR, 'a[href*="/questions/"]')) > 0
    )

    links = driver.find_elements(
        By.CSS_SELECTOR, 'a[href*="/questions/"]'
    )

    for link in links:

        article_url = link.get_attribute("href")
        title = link.get_attribute("data-testid")

        if not article_url:
            continue

        # Remove duplicate URLs
        article_url = urljoin(URL, article_url)

        articles[article_url] = {
            "title": link.text.strip(),
            "category": "Payments",
            "source_url": article_url
        }

finally:
    driver.quit()


OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["title", "category", "source_url"]
    )

    writer.writeheader()
    writer.writerows(articles.values())


print("Articles discovered:", len(articles))
print("Saved to:", OUTPUT)