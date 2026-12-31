
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json


HEADERS = {
    "User-Agent": "CourseAggregatorBot/1.0 (educational project)"
}


def extract_courses(url, provider):
    courses = []

    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        scripts = soup.find_all(
            "script",
            type="application/ld+json"
        )

        def process_data(data):
            if isinstance(data, list):
                for item in data:
                    process_data(item)

            elif isinstance(data, dict):
                item_type = data.get("@type", [])

                if isinstance(item_type, str):
                    item_type = [item_type]

                if "Course" in item_type:
                    title = data.get("name", "Unknown Course")

                    course_url = data.get("url", url)

                    description = data.get("description", "")

                    provider_name = data.get("provider", provider)

                    if isinstance(provider_name, dict):
                        provider_name = provider_name.get(
                            "name", provider
                        )

                    courses.append({
                        "title": title,
                        "provider": provider_name,
                        "duration": data.get("timeRequired", "Not specified"),
                        "category": data.get("courseCode", "General"),
                        "price": "Check provider website",
                        "course_url": course_url,
                        "source_url": url,
                        "last_checked": datetime.now().isoformat(
                            timespec="seconds"
                        )
                    })

                for value in data.values():
                    if isinstance(value, (dict, list)):
                        process_data(value)

        for script in scripts:
            try:
                data = json.loads(script.string or script.get_text())
                process_data(data)

            except (json.JSONDecodeError, TypeError):
                continue

        if not courses:
            print(f"No supported course data found: {url}")

        return courses

    except requests.RequestException as error:
        print(f"Website error: {url}")
        print(error)

        return []


if __name__ == "__main__":

    print("ONLINE COURSE AGGREGATOR")
    print("-----------------------")

    sources = [
        {
            "provider": "freeCodeCamp",
            "url": "https://www.freecodecamp.org/catalog"
        },
        {
            "provider": "OpenLearn",
            "url": "https://www.open.edu/openlearn/free-courses/full-catalogue/"
        },
        {
            "provider": "MIT OpenCourseWare",
            "url": "https://ocw.mit.edu/courses/"
        }
    ]

    all_courses = []

    for source in sources:
        result = extract_courses(
            source["url"],
            source["provider"]
        )

        all_courses.extend(result)

    print("\nTotal courses found:", len(all_courses))

    for course in all_courses:
        print("\nCourse:", course["title"])
        print("Provider:", course["provider"])
        print("Duration:", course["duration"])
        print("URL:", course["course_url"])
