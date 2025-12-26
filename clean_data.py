
import json
import re

print("🧽 Starting Data Cleaning...")

# load scraped data
with open("output.json", "r", encoding="utf-8") as f:
    data = json.load(f)

cleaned_reviews = []

for review in data:
    if isinstance(review, str):
        text = review.strip()                       # remove extra spaces
        text = re.sub(r"\s+", " ", text)            # remove many spaces
        text = re.sub(r"http\S+", "", text)         # remove links
        text = re.sub(r"[^a-zA-Z0-9.,!? ]", "", text) # remove emojis/symbols
        cleaned_reviews.append(text)

# save cleaned data
with open("cleaned_output.json", "w", encoding="utf-8") as f:
    json.dump(cleaned_reviews, f, indent=4)

print("✨ DONE! Clean reviews saved in: cleaned_output.json")
print("📄 Open the file to see results")