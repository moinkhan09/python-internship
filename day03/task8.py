tasks = []

# Adding 5 tasks
tasks.append("Study Python")
tasks.append("Complete homework")
tasks.append("Practice coding")
tasks.append("Read a book")
tasks.append("Learn GitHub")

print("All tasks:", tasks)

# Removing 2 tasks
tasks.remove("Read a book")
tasks.remove("Learn GitHub")

print("Remaining tasks:")

for task in tasks:
    print("-", task)
