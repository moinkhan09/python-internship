
# Day 18 - Task 4
# Only Positive Decorator

def only_positive(func):
    def wrapper(a, b):
        if a < 0 or b < 0:
            print("Negative input not allowed")
        else:
            result = func(a, b)
            print(result)

    return wrapper


@only_positive
def add(a, b):
    return a + b


add(10, 20)
add(-5, 10)
add(5, -3)
