class MobilePhone:
    def __init__(self, brand, model, battery):
        self.__brand = brand
        self.__model = model
        if 0 <= battery <= 100:
            self.__battery = battery
        else:
            raise ValueError("Battery must be between 0 and 100.")

    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model

    def get_battery(self):
        return self.__battery

    def charge(self, amount):
        if amount <= 0:
            raise ValueError("Charge amount must be positive.")

        self.__battery += amount
        if self.__battery > 100:
            self.__battery = 100

    def use_battery(self, amount):
        if amount <= 0:
            raise ValueError("Usage amount must be positive.")

        self.__battery -= amount
        if self.__battery < 0:
            self.__battery = 0

    def __str__(self):
        return (
            f"Brand: {self.__brand}\n"
            f"Model: {self.__model}\n"
            f"Battery: {self.__battery}%\n"
        )


phone1 = MobilePhone("Samsung", "Galaxy S24", 80)
print(phone1)

charge_amount = 10
phone1.charge(charge_amount)
print(f"Charging: {charge_amount}%")
print(f"New Battery: {phone1.get_battery()}%")

