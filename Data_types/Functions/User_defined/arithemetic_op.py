print("A.Addition \nB.Subtraction \nC.Multiplication \nD.Division ")
n1=int(input("Enter first number:"))
n2=int(input("Enter second number:"))
c=input("Enter your choice:").upper()
if c=="A":
    def add(x,y):
        return x+y
    print(add(n1,n2))
elif c == "B":
    def sub(x, y):
        return x - y
    print(sub(n1,n2))
elif c == "C":
    def mul(x, y):
        return x * y
    print(mul(n1, n2))
elif c == "D":
    def div(x, y):
        return x / y
    print(div(n1, n2))
else:
    print("Invalid choice!")


