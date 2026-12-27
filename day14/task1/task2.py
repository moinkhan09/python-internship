
import requests
from bs4 import BeautifulSoup

url = "https://example.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

# Extract main title
heading = soup.find("h1")

if heading:
    title = heading.text
else:
    title = "Title not found"

# Extract link destination
link_tag = soup.find("a")

if link_tag:
    link = link_tag.get("href")
else:
    link = "Link not found"

# Print results
print("Page Title:", title)
print("Link URL:", link)
