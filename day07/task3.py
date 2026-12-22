import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        return math.pi * self.radius ** 2

    @property
    def circumference(self):
        return 2 * math.pi * self.radius


circle1 = Circle(7)

print("Radius:", circle1.radius)
print("Area:", circle1.area)
print("Circumference:", circle1.circumference)
