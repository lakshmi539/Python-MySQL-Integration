try:
    pin=1234
    balance=10000
    n=int(input("Please enter your PIN:"))
    if n==pin:
        a=int(input('Please enter the amount to withdraw:'))
        balance-=a
        print("Account Balance:",balance)
    else :
        raise ValueError
except ValueError:
    print("Please enter a correct value")
except Exception as e:
    print("Error Occured!")
    print(e)
finally:
    print("Thankyou for using atm!")