
import json

# Load sentiment results
with open("sentiment_results.json", "r", encoding="utf-8") as file:
    data = json.load(file)

positive = 0
negative = 0
neutral = 0

# Count sentiments
for item in data:
    if item["sentiment"] == "Positive":
        positive += 1
    elif item["sentiment"] == "Negative":
        negative += 1
    else:
        neutral += 1

# Print results
print("📊 Sentiment Summary Report")
print("---------------------------")
print(f"😊 Positive reviews: {positive}")
print(f"😐 Neutral reviews:  {neutral}")
print(f"😡 Negative reviews: {negative}")

# Save summary to file
summary = {
    "Positive": positive,
    "Neutral": neutral,
    "Negative": negative
}

with open("summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=4)

print("\n🎯 Done! Summary saved in summary.json")
print("👉 Open summary.json to view results.")