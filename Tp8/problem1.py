from abc import ABC ,abstractmethod
import math
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimatre(self):
        pass
class Circle(Shape):
    def  __init__(self,raduis):
        self.raduis=raduis
    def area(self):
        return 3.14159 *self.raduis**2
    def perimatre(self):
        return 2*3.14159*self.raduis
class Rectangle(Shape):
    def __init__(self , lenght , weidth):
        self.lenght=lenght
        self.weidth = weidth
    def area(self):
        return self.weidth*self.lenght
    def perimatre(self):
        return 2*(self.lenght+self.weidth)
class Triangle(Shape):
    def __init__(self, side_a: float, side_b: float, side_c: float):
        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c

    def perimeter(self) -> float:
        return self.side_a + self.side_b + self.side_c

    def area(self) -> float:
        # ប្រើរូបមន្ត Heron ដោយផ្អែកលើប្រវែងជ្រុងទាំងបី
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.side_a) * (s - self.side_b) * (s - self.side_c))


if __name__ == "__main__":
    circle = Circle(5)
    rectangle = Rectangle(4, 6)
    triangle = Triangle(3, 4, 5)

    shapes = [circle, rectangle, triangle]

    for shape in shapes:
        print(f"--- {type(shape).__name__} ---")
        print(f"Area: {shape.area():.2f}")
        print(f"Perimeter: {shape.perimeter():.2f}\n")




        