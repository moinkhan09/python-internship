class Stack:
    def __init__(self):
        self.__items = []

    def push(self, item):
        self.__items.append(item)

    def pop(self):
        if len(self.__items) > 0:
            return self.__items.pop()
        else:
            return "Stack is empty"

    def __str__(self):
        return f"Stack: {self.__items}"


my_stack = Stack()

my_stack.push(10)
my_stack.push(20)
my_stack.push(30)

print(my_stack)

print("Removed:", my_stack.pop())

print(my_stack)
