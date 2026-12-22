words = ["apple", "ant", "banana", "ball", "cat", "car"]

grouped = {}

for word in words:
    grouped.setdefault(word[0], []).append(word)

print(grouped)
