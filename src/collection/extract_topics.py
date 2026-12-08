import json
import csv
from pathlib import Path
from bs4 import BeautifulSoup

# Project paths
INPUT_FILE = Path("data/raw/html/stripe_homepage.html")
JSON_OUTPUT = Path("data/metadata/topics.json")
CSV_OUTPUT = Path("data/metadata/topics.csv")


def extract_topics(html_path):

    html = html_path.read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup.find_all("meta"):

        content = tag.get("content", "")

        if '"topics"' in content:
            metadata = json.loads(content)
            return metadata.get("topics", [])

    return []


# Extract topics
topics = extract_topics(INPUT_FILE)

# Create output directory
JSON_OUTPUT.parent.mkdir(parents=True, exist_ok=True)

# Save JSON
JSON_OUTPUT.write_text(
    json.dumps(topics, indent=4, ensure_ascii=False),
    encoding="utf-8"
)

# Save CSV
with CSV_OUTPUT.open("w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["title", "url"]
    )

    writer.writeheader()
    writer.writerows(topics)


print("Topics extracted:", len(topics))
print("JSON saved:", JSON_OUTPUT)
print("CSV saved:", CSV_OUTPUT)