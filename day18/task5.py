
# Day 18 - Task 5
# Decorator Factory

def greet_with(name):
    def decorator(func):
        def wrapper():
            print(f"Hello, {name}! Before execution")

            func()

            print(f"Goodbye, {name}! After execution")

        return wrapper
    return decorator


@greet_with("Student")
def show_report():
    print("Generating report...")


show_report()
