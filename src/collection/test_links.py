from bs4 import BeautifulSoup
from urllib.parse import urljoin

html = """
<html>
    <body>
        <a data-testid="article-item-link"
           href="/questions/article-1">
            Article 1
        </a>

        <a data-testid="article-item-link"
           href="/questions/article-2">
            Article 2
        </a>

        <a data-testid="article-item-link"
           href="/questions/article-3">
            Article 3
        </a>
    </body>
</html>
"""

base_url = "https://support.stripe.com"

soup = BeautifulSoup(html, "html.parser")

links = soup.select('a[data-testid="article-item-link"]')

unique_urls = set()

for link in links:

    title = link.get_text(strip=True)

    href = link.get("href")

    if href:
        absolute_url = urljoin(base_url, href)

        unique_urls.add(absolute_url)

        print(f"Title: {title}")
        print(f"URL: {absolute_url}")
        print("-" * 40)

print("Total unique URLs:", len(unique_urls))