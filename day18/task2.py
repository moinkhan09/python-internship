
# Day 18 - Task 2
# Shout Decorator

def shout(func):
    def wrapper():
        result = func()
        print(result.upper())
    return wrapper


@shout
def greet():
    print("hello world")


greet()
