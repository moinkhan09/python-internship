numbers = [12, 25, 12, 45, 67, 25, 89, 45, 10, 67, 90, 10, 33, 89, 50]

result = []

for n in numbers:
    if n not in result:
        result.append(n)

print("Original list:", numbers)
print("Without duplicates:", result)
