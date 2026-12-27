import requests
import time

# List of URLs
urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3"
]

# Loop through URLs
for i, url in enumerate(urls):
    response = requests.get(url)

    print("URL:", url)
    print("Status Code:", response.status_code)

    # Wait for 2 seconds before next request
    if i < len(urls) - 1:
        time.sleep(2)