try:
    n1=int(input("Enter a number:"))
    n2=int(input("Enter another number:"))
    result=n1/n2
    print(result)
except ZeroDivisionError:
    print("Division by Zero!")
except Exception:
    print("Something went wrong!")
else:
    print("Division Successfull!")