class Animal():
    def sound(self):
        return "some animals sound "
class Dog(Animal):
    def sound(self):
        return "woof woof"

class Cat(Animal):
    def sound(self):
        return "Meow Meow"
class Cow(Animal):
    def sound(self):
        return "Mow Mow"
class Duck(Animal):
    def sound(self):
        return "Kab Kab Kab"
class Lion(Animal):
    def sound(self):
        return "Heum Heum"
def make_sound( animal):
    print(animal.sound())
    
animals=[Dog() , Cat() , Cow() , Duck() , Lion()]

for animal in animals:
    make_sound(animal)