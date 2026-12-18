
class Loan:
    loan = []
    def create_loan(self):
        loan_id = int(input("Enter your id: "))
        customer_name = input("Enter your name: ")
        loan_amount = float(input("Enter your amount: "))
        interest_rate = float(input("Enter your interest rate: "))
        duration = float(input("Enter your duration in years: "))
        l = {
            "id": loan_id,
            "name": customer_name,
            "amount": loan_amount,
            "interest": interest_rate,
            "duration": duration,
            "simple_interest": 0,
            "tot_amt": 0,
            "monthly_payment": 0
        }
        self.loan.append(l)
        self.calculate_interest(l)
        self.calculate_total(l)
        self.calculate_monthly_payment(l)
        print("Loan created successfully!")

    def find_loan(self):
        loan_id = int(input("Enter your loan ID: "))
        for i in self.loan:
            if i["id"] == loan_id:
                return i
        print("Loan not found!")
        return None
    def calculate_interest(self, i):
        si = (i["interest"] * i["duration"] * i["amount"]) / 100
        i["simple_interest"] = si
        return si
    def calculate_total(self, i):
        total = i["amount"] + i["simple_interest"]
        i["tot_amt"] = total
        return total
    def calculate_monthly_payment(self, i):
        monthly = i["tot_amt"] / (i["duration"] * 12)
        i["monthly_payment"] = monthly
        return monthly
    def display_loan_details(self):
        i = self.find_loan()
        if i is not None:
            print("Loan ID:", i["id"])
            print("Customer Name:", i["name"])
            print("Loan Amount:", i["amount"])
            print("Interest Rate:", i["interest"])
            print("Duration:", i["duration"], "years")
            print("Simple Interest:", i["simple_interest"])
            print("Total Amount:", i["tot_amt"])
            print("Monthly Payment:", i["monthly_payment"])

    def update_loan(self):
        i = self.find_loan()

        if i is not None:
            amt = float(input("Enter your new amount: "))
            i["amount"] = amt
            self.calculate_interest(i)
            self.calculate_total(i)
            self.calculate_monthly_payment(i)
            print("Loan amount updated successfully!")

l = Loan()
while True:
    print("\n______Bank Loan Management System______")
    print("1. Create Loan")
    print("2. Calculate Interest")
    print("3. Calculate Total")
    print("4. Monthly Payment")
    print("5. Display Loan Details")
    print("6. Update Loan")
    print("7. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        l.create_loan()
    elif choice == 2:
        i = l.find_loan()
        if i is not None:
            print("Simple Interest:", l.calculate_interest(i))
    elif choice == 3:
        i = l.find_loan()
        if i is not None:
            l.calculate_interest(i)
            print("Total Amount:", l.calculate_total(i))
    elif choice == 4:
        i = l.find_loan()
        if i is not None:
            l.calculate_interest(i)
            l.calculate_total(i)
            print("Monthly Payment:", l.calculate_monthly_payment(i))
    elif choice == 5:
        l.display_loan_details()
    elif choice == 6:
        l.update_loan()
    elif choice == 7:
        print("Exiting Bank Loan Management System!")
        break
    else:
        print("Invalid choice!")
