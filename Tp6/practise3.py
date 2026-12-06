class Rectangle:
    def __init__(self, length, width):
        self.__length = length
        self.__width = width

    def get_length(self):
        return self.__length

    def get_width(self):
        return self.__width

    def set_length(self, length):
        if length > 0:
            self.__length = length
        else:
            raise ValueError("Length must be greater than 0")

    def set_width(self, width):
        if width > 0:
            self.__width = width
        else:
            raise ValueError("Width must be greater than 0")

    def area(self):
        return self.__length * self.__width

    def perimeter(self):
        return 2 * (self.__width + self.__length)

    def __str__(self):
        return (
            f"Length : {self.__length}\n"
            f"Width : {self.__width}\n"
            f"Area : {self.area()}\n"
            f"Perimeter : {self.perimeter()}"
        )

rectangle = Rectangle(5, 10)
print(rectangle)

