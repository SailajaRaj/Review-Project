
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time
import json

print("\n✨ Program started ✨")
company = input("Enter company name: ")
source = input("Enter website (G2 or Capterra): ").lower()

# Create URL
if source == "g2":
    url = f"https://www.g2.com/search?query={company}"
elif source == "capterra":
    url = f"https://www.capterra.com/search/?query={company}"
else:
    print("❌ Wrong input! Type G2 or Capterra")
    exit()

print("⏳ Please wait... Opening browser...")

# Start Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get(url)
driver.maximize_window()
time.sleep(6)

reviews = []

try:
    if source == "g2":
        print("👉 Clicking first result...")
        driver.find_element(By.CSS_SELECTOR, "a[itemprop='url']").click()
        time.sleep(5)

        print("👉 Searching Reviews section...")
        btn_texts = ["Read reviews", "Reviews", "See all reviews"]
        found = False
        for t in btn_texts:
            try:
                driver.find_element(By.XPATH, f"//a[contains(text(),'{t}')]").click()
                found = True
                break
            except:
                pass

        if not found:
            print("⚠️ Please click Reviews manually!")
            time.sleep(20)

    # CAPTERRA
    elif source == "capterra":
        print("👉 Clicking first product...")
        driver.find_element(By.CSS_SELECTOR, "a[href*='/p/']").click()
        time.sleep(5)

        print("👉 Searching Reviews button...")
        review_buttons = [
            "View all reviews", "Read reviews", "See all reviews",
            "Customer Reviews", "reviews"
        ]

        clicked = False
        for text in review_buttons:
            try:
                driver.find_element(By.XPATH, f"//a[contains(text(),'{text}')]").click()
                clicked = True
                print("✅ Reviews page opened!")
                break
            except:
                continue

        if not clicked:
            print("⚠️ Review button not found! Please click manually.")
            time.sleep(20)

    # -----------------------------------
    # Scroll & Extract reviews
    # -----------------------------------
    print("🔽 Scrolling to load reviews...")
    for _ in range(5):              # scroll 5 times
        driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
        time.sleep(3)

    print("📌 Collecting reviews...")

    review_elements = driver.find_elements(By.CSS_SELECTOR, "p, div, span")

    for r in review_elements:
        text = r.text.strip()
        if len(text) > 40 and "." in text:  # filter valid reviews
            reviews.append(text)

except Exception as e:
    print("⚠️ Error:", e)

# Save to JSON
with open("output.json", "w", encoding="utf-8") as f:
    json.dump(reviews, f, indent=4, ensure_ascii=False)

print(f"\n🎉 DONE! Reviews saved in: output.json")
print("📂 Open the file to see results")
print("🖥️ Browser will stay open. Close manually if needed.\n")