try:
    n=int(input("Enter a number:"))
    n1=int(input("Enter another number:"))
    res=n/n1
    print(res)
except Exception as e:
    print("There is an error")
    print(e)