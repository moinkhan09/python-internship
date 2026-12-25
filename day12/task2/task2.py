import requests

url = "https://httpbin.org/status/404"

try:
    response = requests.get(url)

    print("Status Code:", response.status_code)

    if response.status_code == 200:
        print("Request Successful")
    elif response.status_code == 404:
        print("Error: Page Not Found")
    else:
        print("Something went wrong")

except requests.exceptions.RequestException as e:
    print("Connection Error:", e)