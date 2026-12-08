from pathlib import Path
from bs4 import BeautifulSoup

# Read saved HTML
html_path = Path("data/raw/html/stripe_homepage.html")
html = html_path.read_text(encoding="utf-8")

# Parse HTML
soup = BeautifulSoup(html, "html.parser")

# Extract page title
page_title = soup.title.get_text(strip=True)

print("Page title:", page_title)

# Extract all headings
headings = soup.select("h1, h2, h3")

print("\nHeadings found:")

for heading in headings:
    print(heading.get_text(" ", strip=True))

print("\nTotal headings:", len(headings))


# Inspect the page structure

print("Body exists:", soup.body is not None)

print("Number of divs:", len(soup.select("div")))
print("Number of links:", len(soup.select("a")))
print("Number of buttons:", len(soup.select("button")))

print("\nFirst 15 links:")

for link in soup.select("a")[:15]:
    title = link.get_text(" ", strip=True)
    href = link.get("href")

    if title or href:
        print("Title:", title)
        print("URL:", href)
        print("-" * 30)
        
print(soup.body.get_text(" ", strip=True))
print("\nJavaScript files:")

for script in soup.select("script[src]"):
    print(script.get("src"))
print("\nFull HTML:")
print(soup.prettify()[:5000])

import json

# Find the metadata element
meta = soup.find("meta", attrs={"name": "description"})

print("Description:", meta.get("content") if meta else None)

# Find metadata containing the topics
for tag in soup.find_all("meta"):
    content = tag.get("content", "")

    if '"topics"' in content:
        data = json.loads(content)

        print("\nAvailable topics:")

        for topic in data.get("topics", []):
            print(topic["title"], "->", topic["url"])

        break