
# Day 17 - Task 5
# Infinite Generator

def natural_numbers():
    number = 1

    while True:
        yield number
        number += 1


numbers = natural_numbers()

for i in range(8):
    print(next(numbers))
