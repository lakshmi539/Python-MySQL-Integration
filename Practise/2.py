def check_balance(balance):
    return balance
def deposit(balance):
    amount=float(input("Enter amount:"))
    if amount<0:
        raise ValueError
    else:
        balance+=amount
        print("Deposit Successful")
        return balance
def withdrawal(balance):
    a=float(input("Enter the amount to withdraw:"))
    balance-=a
    print("Withdrawal Successful")
    return balance
def exit():
    print("Thankyou for using atm!")
try:
    pin=1234
    current_balance=10000
    for i in range(3):
        p=int(input("Enter pin:"))
        if p!=pin:
            print("Incorrect PIN")
            if i==2:
                print("Card Blocked!")
        else:
            while True:
                print("\n1.Check Balance\n2.Deposit\n3.Withdrawal\n4.Exit\n")
                choice=int(input("Enter your choice:"))
                match choice:
                    case 1:
                        print("Balance:", check_balance(current_balance))
                    case 2:
                        current_balance=deposit(current_balance)
                    case 3:
                        current_balance=withdrawal(current_balance)
                    case 4:
                        exit()
                        break
                    case _:
                        print("Invalid Choice!")
            break
except ValueError:
    print("Incorrect PIN")
