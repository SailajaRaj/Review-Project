
# ⭐ Review Scraper Project

This project collects reviews from **Capterra**, cleans the data, and performs **sentiment analysis** (Positive / Neutral / Negative).

---

## 📌 Features
- 🌐 Scrapes reviews from Capterra
- 🧹 Cleans messy text data
- 🧠 Detects sentiment using TextBlob
- 📊 Creates summary report

---

## 📂 Project Files
| File Name | Purpose |
|-----------|----------|
| `review_scraper.py` | Scrapes reviews from website |
| `clean_data.py` | Cleans the scraped data |
| `sentiment_analysis.py` | Performs sentiment analysis |
| `output.json` | Raw review data |
| `cleaned_output.json` | Cleaned review data |
| `sentiment_results.json` | Sentiment results |
| `summary.json` | Sentiment summary |

---

## 📌 How to Run the Project

### 1️⃣ Scrape reviews:
```bash
python review_scraper.py