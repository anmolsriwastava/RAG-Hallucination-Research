import csv

from selenium import webdriver
from selenium.webdriver.common.by import By

with open("data/metadata/articles.csv", encoding="utf-8") as file:
    articles = list(csv.DictReader(file))

article = articles[0]

driver = webdriver.Chrome()

try:
    driver.get(article["source_url"])

    print("URL:", driver.current_url)
    print("Page title:", driver.title)

    print("\nH1 elements:")
    for element in driver.find_elements(By.TAG_NAME, "h1"):
        print(element.text)

    print("\nMain content elements:")
    elements = driver.find_elements(
        By.CSS_SELECTOR,
        'main[data-testid="cms-support-content"]'
    )

    print("Found:", len(elements))

    if elements:
        print(elements[0].text[:2000])

finally:
    driver.quit()