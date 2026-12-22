class Inventory:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

    def __getitem__(self, index):
        return self.items[index]


store = Inventory(["Laptop", "Mouse", "Keyboard", "Monitor"])

print("Total Items:", len(store))
print("First Item:", store[0])
print("Second Item:", store[1])
