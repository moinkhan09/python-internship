numbers = [10, 25, 45, 67, 89, 34, 90, 56]

largest = second_largest = float('-inf')

for n in numbers:
    if n > largest:
        second_largest = largest
        largest = n
    elif n > second_largest and n != largest:
        second_largest = n

print("Second largest number:", second_largest)
