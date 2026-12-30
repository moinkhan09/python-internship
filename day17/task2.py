
# Day 17 - Task 2
# Custom Iterator Class

class EvenNumbers:
    def __init__(self, n):
        self.n = n
        self.count = 0
        self.number = 2

    def __iter__(self):
        return self

    def __next__(self):
        if self.count < self.n:
            result = self.number
            self.number += 2
            self.count += 1
            return result
        else:
            raise StopIteration


even = EvenNumbers(4)

for num in even:
    print(num)
