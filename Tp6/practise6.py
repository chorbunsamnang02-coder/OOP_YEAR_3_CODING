class BankCustomer:
    def __init__(self, name, customer_id, balance=0):
        self.__name = name
        self.__customer_id = customer_id
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.__balance = balance
    def get_name(self):
        return self.__name
    def get_customer_id(self):
        return self.__customer_id
    def get_balance(self):
        return self.__balance
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
    def transfer(self, other, amount):
        if not isinstance(other, BankCustomer):
            raise TypeError("Recipient must be a BankCustomer.")
        if self is other or self.__customer_id == other.get_customer_id():
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
    def __str__(self):
        return (
            f"Customer: {self.__name}\n"
            f"Customer ID: {self.__customer_id}\n"
            f"Initial Balance: {self.__balance}"
        )
customer1 = BankCustomer("Jenny", "C001", 2000)
customer2 = BankCustomer("Dara", "C002", 1500)
customer3 = BankCustomer("Lina", "C003", 3000)
print("---------- BANK CUSTOMER SYSTEM ----------\n")
print(customer1)
print()
deposit_amount = 500
customer1.deposit(deposit_amount)
print(f"Deposit: {deposit_amount}")
print(f"New Balance: {customer1.get_balance()}")
print()
transfer_amount = 300
customer1.transfer(customer2, transfer_amount)
print(f"Transfer: {transfer_amount}")
print(f"Remaining Balance: {customer1.get_balance()}")
print("\n========== TRANSACTION COMPLETED ==========")
customer3.withdraw(200)
