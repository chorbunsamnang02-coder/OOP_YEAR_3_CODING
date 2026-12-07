class Account:
    def __init__(self , owner , balance):
        self.owner = owner
        self.balance = balance
    def deposit(self ,amount):
        self.balance+=amount
        return self.balnce
    def withdraw(self , amount):
        self.balance+=amount
        return self.balance
class SavingAccount(Account):
    def __init__(self, owner, balance , interest_rate):
        super().__init__(owner, balance)
        self.interest_rate=interest_rate
    def calculate_interest(self , ):
        return (self.interest_rate*self.balance)/100
    def display_info(self):
        print("Savings Account")
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance}")
        print(f"Interest Rate: {self.interest_rate}%")
        print(f"Interest: {int(self.calculate_interest())}")
class CurrentAccount(Account):
    def __init__(self, owner, balance , overdraft_limit):
        super().__init__(owner, balance)
        self.overd_limit=overdraft_limit
    def withdraw(self, amount):
        if 0< amount<self.balnce+self.overd_limit:
            self.balnce-=amount
        else:
            print("Overdraft lomit exceed !!!")
    def display_info(self):
        print("Current Account")
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance}")
        print(f"Overdraft Limit: {self.overd_limit}")

savings = SavingAccount("Visal", 2000, 5)
savings.display_info()

print()

current = CurrentAccount("Dara", 2000, 500)
current.display_info()

    


