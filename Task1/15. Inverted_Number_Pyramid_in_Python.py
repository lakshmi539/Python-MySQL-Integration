# 15.   Inverted Number Pyramid in Python
n=int(input("Enter no of rows: "))
for i in range(n,0,-1):
    print(" "*(n-i)*2,end="")
    for j in range(1,i+1):
        print(j,end=" ")
    for j in range(i-1,0,-1):
        print(j,end=" ")
    print()
