rows=int(input("Enter rows:"))
for i in range(1,rows+1):
    print(" "*(rows-i)*2,end="")
    for j in range(2*i-1):
        print("*",end=" ")
    print()