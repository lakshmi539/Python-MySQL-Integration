#IndexError Handling
try:
    l=[1,2,3,4,5]
    print(l)
    n=int(input("Enter the index to access:"))
    print("Value is:",l[n])
except IndexError:
    print("Invalid Index!")