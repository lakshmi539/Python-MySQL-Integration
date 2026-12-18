class BankAccount:
    def __init__(self,acc_holder,acc_no,balance):
        self.acc_holder=acc_holder
        self.acc_no=acc_no
        self.balance=balance
    def display(self):
        print("Name:",self.acc_holder)
        print("Account_No:",self.acc_no)
        print("Balance:",self.balance)
    def deposit(self):
        amt=float(input("Enter amount:"))
        self.balance+=amt
        print("Balance:",self.balance)
    def withdraw(self):
        a=float(input("Enter the amount to withdraw:"))
        self.balance-=a
        print("Amount withdraw successful!")
    def get_balance(self):
        return self.balance
b=BankAccount("Lakshmi",1234,12000)
b.display()
b.deposit()
b.withdraw()
b.get_balance()

