
# Day 17 - Task 3
# Generator Function

def filter_positive(numbers):
    for num in numbers:
        if num > 0:
            yield num


values = [3, -1, 7, -9, 0, 5, -2]

for number in filter_positive(values):
    print(number)
