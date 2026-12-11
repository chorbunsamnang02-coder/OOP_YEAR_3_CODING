from abc import ABC, abstractmethod
class BankAccount(ABC):
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.owner = owner
        self._balance = balance
    @abstractmethod
    def deposit(self, amount):
        pass
    @abstractmethod
    def withdraw(self, amount):
        pass
    def get_balance(self):
        return self._balance
class SavingAccount(BankAccount):
    def __init__(self, owner, balance=0, interest_rate=0.02):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
    def deposit(self, amount):
        if amount <= 0:
            print(f"[{self.owner} - SavingAccount] Invalid deposit amount: {amount}. Must be positive.")
            return
        self._balance += amount
        print(f"[{self.owner} - SavingAccount] Deposited {amount}. New balance: {self._balance}")
    def withdraw(self, amount):
        if amount <= 0:
            print(f"[{self.owner} - SavingAccount] Invalid withdrawal amount: {amount}. Must be positive.")
            return
        if amount > self._balance:
            print(
                f"[{self.owner} - SavingAccount] Withdrawal failed: {amount} exceeds "
                f"available balance ({self._balance}).")
            return
        self._balance -= amount
        print(f"[{self.owner} - SavingAccount] Withdrew {amount}. New balance: {self._balance}")
class CurrentAccount(BankAccount):
    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)
    def deposit(self, amount):
        if amount <= 0:
            print(f"[{self.owner} - CurrentAccount] Invalid deposit amount: {amount}. Must be positive.")
            return
        self._balance += amount
        print(f"[{self.owner} - CurrentAccount] Deposited {amount}. New balance: {self._balance}")
    def withdraw(self, amount):
        if amount <= 0:
            print(f"[{self.owner} - CurrentAccount] Invalid withdrawal amount: {amount}. Must be positive.")
            return
        if amount > self._balance:
            print(
                f"[{self.owner} - CurrentAccount] Withdrawal failed: {amount} exceeds "
                f"available balance ({self._balance}).")
            return
        self._balance -= amount
        print(f"[{self.owner} - CurrentAccount] Withdrew {amount}. New balance: {self._balance}")

if __name__ == "__main__":
    saving = SavingAccount("Dara", 500)
    current = CurrentAccount("Sophea", 1000)

    print("--- Testing SavingAccount ---")
    saving.deposit(200)
    saving.deposit(-50)
    saving.withdraw(900)
    saving.withdraw(150)
    print(f"Final Saving Balance : {saving.get_balance()}\n")

    print("--- Testing CurrentAccount ---")
    current.deposit(300)
    current.deposit(0)
    current.withdraw(1500)
    current.withdraw(400)
    print(f"Final Current Balance: {current.get_balance()}")