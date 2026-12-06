class Rectangle:
    def __init__(self, width, length):
        if not Rectangle.is_valid(width, length):
            raise ValueError("Width and length must be positive numbers.")
        self.width = width
        self.length = length

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

    @staticmethod
    def is_valid(width, length):
        return width > 0 and length > 0
    def display(self):
        print(f"Width: {self.width}")
        print(f"Length: {self.length}")
        print(f"Area: {self.area()}")
        print(f"Perimeter: {self.perimeter()}\n")
rect1 = Rectangle(5, 10)
rect2 = Rectangle(4, 8)
rect3 = Rectangle(7, 12)
print("Rectangle 1:")
rect1.display()
print("Rectangle 2:")
rect2.display()
print("Rectangle 3:")
rect3.display()