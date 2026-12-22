def create_frozenset(items):
    return frozenset(items)

numbers = [10, 20, 30, 20, 40]

result = create_frozenset(numbers)

print(result)
print("Total Unique Items:", len(result))
