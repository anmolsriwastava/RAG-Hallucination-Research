import csv
import json
from pathlib import Path

TOPICS_FILE = Path("data/metadata/topics.json")
OUTPUT_FILE = Path("data/metadata/article_manifest.csv")

topics = json.loads(TOPICS_FILE.read_text(encoding="utf-8"))

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:

    fields = [
        "article_id",
        "title",
        "category",
        "source_url",
        "collection_status"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for index, topic in enumerate(topics, start=1):

        writer.writerow({
            "article_id": f"TOPIC_{index:03d}",
            "title": "",
            "category": topic["title"],
            "source_url": topic["url"],
            "collection_status": "pending"
        })

print(f"Created manifest with {len(topics)} topic entries.")