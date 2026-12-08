import requests

url = input("Enter the Stripe article URL: ")

response = requests.get(
    url,
    timeout=20
)

print("Status code:", response.status_code)
print("Final URL:", response.url)
print("Content type:", response.headers.get("Content-Type"))
print("HTML length:", len(response.text))

print("\nFirst 500 characters:")
print(response.text[:500])

from pathlib import Path

output_path = Path("data/raw/html/stripe_homepage.html")

output_path.parent.mkdir(parents=True, exist_ok=True)

output_path.write_text(response.text, encoding="utf-8")

print("HTML saved to:", output_path)