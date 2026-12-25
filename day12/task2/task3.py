import requests

url = input("Enter website URL: ")

try:
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        print("Website is Online")
    else:
        print("Website is Offline")

except requests.exceptions.RequestException:
    print("Website is Offline")