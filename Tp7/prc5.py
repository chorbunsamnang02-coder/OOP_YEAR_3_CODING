class Shape():
    def area(self):
        print("Area")

class Rectangle(Shape):
    def __init__(self , lenght , width):
        super().__init__()
        self.lenght =lenght
        self.width = width
    def area(self):
        return self.width*self.lenght

class Circle(Shape):
    def __init__(self , radius):
        super().__init__()
        self.radius = radius
    def area(self):
        return 3.14 *self.radius*self.radius
class Triangle(Shape):
    def __init__(self , base , height):
        super().__init__()
        self.base = base
        self.height=height
    def area(self):
        return (self.base * self.height)/2

rect =Rectangle(3 ,4)
cir =Circle(2)
tri =Triangle(4,3)
print("Rectangle Area :",rect.area())
print("Circle Area : ",cir.area())
print("triangle Area : ",tri.area())

