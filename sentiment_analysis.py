
import json
from textblob import TextBlob

print("🔍 Starting Sentiment Analysis...")

# Load cleaned reviews
with open("cleaned_output.json", "r", encoding="utf-8") as file:
    clean_reviews = json.load(file)

results = []

# Analyze each review
for review in clean_reviews:
    blob = TextBlob(review)
    score = blob.sentiment.polarity  # -1 to +1

    if score > 0.1:
        mood = "Positive 🙂"
    elif score < -0.1:
        mood = "Negative 😞"
    else:
        mood = "Neutral 😐"

    results.append({"review": review, "sentiment": mood})

# Save results to file
with open("sentiment_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4, ensure_ascii=False)

print("🎉 DONE! Sentiment results saved in: sentiment_results.json")
print("📂 Open the file to see review moods!")