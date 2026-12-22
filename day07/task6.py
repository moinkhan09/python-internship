class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def __eq__(self, other):
        return self.width * self.height == other.width * other.height


rect1 = Rectangle(10, 5)
rect2 = Rectangle(2, 25)

if rect1 == rect2:
    print("Both rectangles have equal area.")
else:
    print("Both rectangles have different areas.")
