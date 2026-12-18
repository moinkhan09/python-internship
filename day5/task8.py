def require_positive(func):
    def wrapper(*args):
        for number in args:
            if number <= 0:
                print("Error: All numbers must be positive!")
                return

        return func(*args)

    return wrapper


@require_positive
def divide(a, b):
    print("Result:", a / b)


divide(20, 5)
divide(20, -5)
divide(10, 0)
