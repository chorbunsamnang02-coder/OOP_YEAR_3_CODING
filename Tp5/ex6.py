class Product:
    store_name ="ITC Online Store"
    product_count=0
    def __init__(self , name , price , quantity):
        self.name = name 
        self.price = price
        self.quantity = quantity
        Product.product_count+=1
    def total_value(self):
        return self.price * self.quantity

    def display_product(self):
        print("Name :" , self.name)
        print("Price : " , self.price)
        print("Quantity : " , self.quantity)
        print(f"Total Value: ${self.total_value()}\n")
    @classmethod
    def get_product_count(cls):
        return cls.product_count
    @staticmethod
    def is_valid_price(price):
        return price>0

p1 = Product("Laptop", 800, 5)
p2 = Product("Mouse", 15, 20)
p3 = Product("Keyboard", 30, 10)

print(f"---------- {Product.store_name} ----------\n")

print("Product 1")
p1.display_product()

print("Product 2")
p2.display_product()

print("Product 3")
p3.display_product()

total_inventory = p1.total_value() + p2.total_value() + p3.total_value()
print(f"Total Products: {Product.get_product_count()}")
print(f"Total Inventory Value: ${total_inventory}")