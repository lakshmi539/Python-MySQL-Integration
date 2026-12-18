try:
    n=int(input("Enter a number:"))
    print("Value entered is:",n)
except:
    print("Error!")
finally:
    print("Always executed!")