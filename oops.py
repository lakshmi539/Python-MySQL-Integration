#Electricity Bill Management System
from Exception_Handling.atm import balance


class ElectricityBill:
    def __init__(self):
        self.customer_number=""
        self.customer_name=""
        self.units_consumed=0
        self.bill_amount=0
    def create_customer(self):
        self.customer_number=int(input("Enter you number:"))
        self.customer_name=input("Enter your name:")
        self.units_consumed=int(input("Enter units consumed:"))
        self.calculate_bill()
    def calculate_bill(self):
        if self.units_consumed<=100:
            total_amount=2*self.units_consumed
        elif self.units_consumed<=300:
            balance=self.units_consumed-100
            total_amount=(100*2)+(balance*3)
        else:
            balance=self.units_consumed-300
            total_amount=(100*2)+(200*3)+(balance*5)
        self.bill_amount=total_amount
    def display_bill(self):
        print("\n----- ELECTRICITY BILL -----")
        print("Customer Number:", self.customer_number)
        print("Customer Name:", self.customer_name)
        print("Units Consumed:", self.units_consumed)
        print("Total Bill Amount: ₹", self.bill_amount)
    def update(self):
        self.units_consumed=int(input("Enter new units:"))
        self.calculate_bill()
        print("Units updated successfully!")
ob=ElectricityBill()
ob.create_customer()
ob.calculate_bill()
ob.display_bill()
ob.update()
ob.display_bill()

