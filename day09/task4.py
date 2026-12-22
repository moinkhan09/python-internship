class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented

        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"({self.x}, {self.y})"


p1 = Point(10, 20)
p2 = Point(10, 20)
p3 = Point(5, 15)

print(p1)
print("Are p1 and p2 equal?", p1 == p2)
print("Are p1 and p3 equal?", p1 == p3)
