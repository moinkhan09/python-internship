numbers = [10, 20, 30, 10, 40, 20, 50, 60, 30, 70, 80, 50, 90, 100, 10]

unique_numbers = []

# Remove duplicate values
for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print(unique_numbers)
