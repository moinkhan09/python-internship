numbers = [10, 25, 45, 80, 60, 90, 35]

largest = numbers[0]
second_largest = None

# Find largest and second largest
for number in numbers:
    if number > largest:
        second_largest = largest
        largest = number
    elif number < largest:
        if second_largest is None or number > second_largest:
            second_largest = number

print("Largest Number:", largest)
print("Second Largest Number:", second_largest)
