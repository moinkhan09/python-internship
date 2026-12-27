import requests

# Custom User-Agent
headers = {
    "User-Agent": "MyStudyBot/1.0"
}

# Send GET request
url = "https://httpbin.org/headers"

response = requests.get(url, headers=headers)

# Parse JSON response
data = response.json()

# Print received User-Agent
print("Received User-Agent:", data["headers"]["User-Agent"])