class Device():
    def __init__(self , brand , price ):
        self.brand =brand 
        self.price = price 
    def device_info(self):
        
        print(f"Brand : {self.brand}")
        print(f"Price : {self.price}")
        
class Computer(Device):
    def __init__(self, brand, price ,processor ,ram):
        super().__init__(brand, price)
        self.prc=processor
        self.ram =ram
    def device_info(self):
        super().device_info()
        
        print(f"Processor : {self.prc}")
        print(f"Ram : {self.ram}")
        

class Laptop(Computer):
    def __init__(self, brand, price , processor ,ram,battery , weight):
        super().__init__(brand, price ,processor, ram)
        self.battery=battery
        self.weight=weight
    def device_info(self):
        super().device_info()
        
        print(f"Battery : {self.battery}")
        print(f"Weight : {self.weight}")
        

lp1=Laptop("Macbook" , "2400 $" , "Chip M4 Pro" ,"24GB" ," 10 h" , "1.5kg")
    
lp1.device_info()