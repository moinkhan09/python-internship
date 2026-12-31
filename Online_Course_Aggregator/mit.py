import requests

API_URL = "https://api.learn.mit.edu/api/v1/courses/"

response = requests.get(
    API_URL, params={"platform": "ocw", "limit": 20}, timeout=30
)
response.raise_for_status()
courses = response.json()["results"]

print("Total courses found:", len(courses))

for course in courses[:5]:
    print(course.get("title"))
    print(course.get("url"))
    print("-" * 40)