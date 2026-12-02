class Product:
    def __init__(self, name, price, quantity):
        self.__name = name
        self.__price = price
        self.__quantity=quantity 
    def get_name(self):
        return self.__name
    def get__price(self):
        return self.__price
    def get_quantity(self):
        return self.__quantity
    def add_stock(self , quantity):
        if quantity >=0:
            self.__quantity += quantity
        else:
            print(" Quantity to add shoud be positive number !!!!")
    def remove_stock(self , quantity):
        if quantity>=0 and quantity<=self.__quantity:
            self.__quantity-=quantity
        else:
            print(" Remove stock should not negative number or larnger than current stock !!!")
    def total_value(self):
        return self.__quantity*self.__price
    def Display_product(self):
        print(f"Product name : {self.__name}" )
        print(f"Price :{self.__price}")
        print(f"Quantity :{self.__quantity}")
        print(f"Total Inventory value : {self.total_value()}")
product1 =Product(" Sugar" , 0.25 , 500)
product2 = Product(" Milk Tea " , 1 , 100)
product3 = Product(" Beer " , 0.5 , 6000)
product1.Display_product()
product2.Display_product()
product3.Display_product()

#operater
product1.add_stock(100)
product1.remove_stock(200)
product1.remove_stock(1000)
product1.Display_product()

