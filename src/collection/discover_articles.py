import csv
import json
import time
from pathlib import Path
from urllib.parse import urljoin

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

# Paths
TOPICS_FILE = Path("data/metadata/topics.json")
OUTPUT_FILE = Path("data/metadata/articles.csv")

BASE_URL = "https://support.stripe.com"


def load_topics():
    return json.loads(TOPICS_FILE.read_text(encoding="utf-8"))


def discover_articles(driver, topic):

    category = topic["title"]
    category_url = urljoin(BASE_URL, topic["url"])

    print(f"\nProcessing: {category}")

    driver.get(category_url)

    wait = WebDriverWait(driver, 20)

    try:
        wait.until(
            lambda d: len(
                d.find_elements(
                    By.CSS_SELECTOR,
                    'a[href*="/questions/"]'
                )
            ) > 0
        )
    except Exception:
        print(f"No article links found: {category}")
        return []

    links = driver.find_elements(
        By.CSS_SELECTOR,
        'a[href*="/questions/"]'
    )

    articles = []

    for link in links:

        article_url = link.get_attribute("href")
        link_text = link.text.strip()

        if not article_url or not link_text:
            continue

        articles.append({
            "title": link_text,
            "category": category,
            "source_url": article_url
        })

    print(f"Articles discovered: {len(articles)}")

    return articles


def main():

    topics = load_topics()

    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)

    all_articles = {}

    try:
        for topic in topics:

            articles = discover_articles(driver, topic)

            for article in articles:

                url = article["source_url"]

                if url not in all_articles:
                    all_articles[url] = article

            # Polite delay between category pages
            time.sleep(2)

    finally:
        driver.quit()

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "title",
                "category",
                "source_url"
            ]
        )

        writer.writeheader()
        writer.writerows(all_articles.values())

    print("\n========== SUMMARY ==========")
    print("Categories processed:", len(topics))
    print("Unique articles discovered:", len(all_articles))
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()