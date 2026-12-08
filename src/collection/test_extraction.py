from bs4 import BeautifulSoup

# Sample HTML
html = """
<html>
    <body>
        <h1 data-testid="page-title">
            Trouble signing in?
        </h1>

        <main data-testid="cms-support-content">

            <h3>Forgot username?</h3>
            <p>Your username is your email address.</p>

            <h3>Forgot password?</h3>
            <p>You can reset your password.</p>

        </main>
    </body>
</html>
"""

# Parse HTML
soup = BeautifulSoup(html, "html.parser")

# 1. Extract title
title_element = soup.select_one(
    'h1[data-testid="page-title"]'
)

title = title_element.get_text(strip=True) if title_element else None

# 2. Extract main article content
content = soup.select_one(
    'main[data-testid="cms-support-content"]'
)

# 3. Extract headings
headings = []

if content:
    for heading in content.select("h3"):
        headings.append(heading.get_text(strip=True))

# 4. Extract paragraphs
paragraphs = []

if content:
    for paragraph in content.select("p"):
        paragraphs.append(paragraph.get_text(strip=True))

# Display results
print("TITLE:")
print(title)

print("\nHEADINGS:")
for heading in headings:
    print(heading)

print("\nPARAGRAPHS:")
for paragraph in paragraphs:
    print(paragraph)
    
    
#Extracting attributes using hyperlink


html = """
<a href="/questions/example-article"
   data-testid="article-item-link">
    Example Article
</a>
"""

soup = BeautifulSoup(html, "html.parser")

link = soup.select_one("a")

print(link.get("href"))
print(link.get("data-testid"))
print(link.get_text(strip=True))

#Extracting multiple links
from bs4 import BeautifulSoup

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

soup = BeautifulSoup(html, "html.parser")

links = soup.select('a[data-testid="article-item-link"]')

for link in links:
    url = link.get("href")
    title = link.get_text(strip=True)

    print(title, url)