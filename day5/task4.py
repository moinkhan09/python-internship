usernames = ["moin", "rahul123", "admin", "mayyuddin", "alex"]

result = list(filter(lambda name: len(name) >= 6, usernames))

print("Valid Usernames:", result)
