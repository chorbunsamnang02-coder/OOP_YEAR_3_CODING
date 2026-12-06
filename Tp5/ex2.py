class BankAccount:
    bank_name="ITC bank"
    def __init__(self , owner , account_number , balance):
        self.owner=owner
        self.account_number =account_number
        self.balance =balance
    def deposit(self , amount):
        self.balance +=amount
        print("Deposit :" , amount)
        print( "Final balance :" ,self.balance )
    def withdraw(self , amount):
        print("Withdraw :" , amount)
        self.balance-=amount
        print(  "Final balance :",self.balance)
    def display_balnce(self):
        
        print("Account owner : " ,self.owner)
        print("Account number :" , self.account_number)
        print("Initial Balance :" , self.balance,"\n")

acc1 = BankAccount("Sophea" , "A001" , 2000)
acc2 =BankAccount("Sina" , "A0123" ,2450)
print("Bank name :" ,acc1.bank_name)
acc1.display_balnce()
print("Bank name :",acc2.bank_name)
acc2.display_balnce()

###Operation
acc1.deposit(200)
acc1.withdraw(1500)
