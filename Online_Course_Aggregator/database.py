import sqlite3
from datetime import datetime

import requests

API_URL = "https://api.learn.mit.edu/api/v1/courses/"
SOURCES = {"ocw": "MIT OpenCourseWare", "mitxonline": "MITx Online"}

db = sqlite3.connect("data/courses.db")
db.execute("""CREATE TABLE IF NOT EXISTS courses (
    course_url TEXT PRIMARY KEY, title TEXT, provider TEXT,
    category TEXT, duration TEXT, price TEXT,
    source_url TEXT, last_checked TEXT)""")

for platform, provider in SOURCES.items():
    try:
        response = requests.get(
            API_URL, params={"platform": platform, "limit": 20}, timeout=30
        )
        response.raise_for_status()
        results = response.json()["results"]
    except (requests.RequestException, ValueError, KeyError) as error:
        print(f"WARNING: {provider} unavailable or changed: {error}")
        continue

    print(provider, "courses received:", len(results))

    for item in results:
        topics = item.get("topics") or []
        prices = ", ".join(str(p) for p in item.get("prices") or [])
        if platform == "ocw":
            price = "Free"
        elif prices:
            price = f"Listed: {prices} (check provider)"
        else:
            price = "Check provider"
        category = topics[0].get("name") if topics else "General"
        duration = (item.get("duration") or "Not specified").capitalize()
        checked = datetime.now().isoformat(timespec="seconds")
        db.execute(
            "INSERT OR REPLACE INTO courses VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (item.get("url"), item.get("title"), provider, category,
             duration, price, response.url, checked),
        )

db.commit()
total = db.execute("SELECT COUNT(*) FROM courses").fetchone()[0]
print("Courses in database:", total)
db.close()