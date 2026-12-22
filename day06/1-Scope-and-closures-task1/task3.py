def make_counter(start):
    count = start

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


counter1 = make_counter(0)
counter2 = make_counter(10)

print("Counter 1:", counter1())
print("Counter 1:", counter1())

print("Counter 2:", counter2())
print("Counter 2:", counter2())
print("Counter 2:", counter2())

print("Final Counter 1:", counter1())
print("Final Counter 2:", counter2())
