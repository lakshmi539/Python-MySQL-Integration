#4. Inverted Pyramid Pattern in Python

row=int(input("Enter no of rows:"))
for i in range(row,0,-1):
    print(" "*(row-i)*2,end=" ")
    for j in range(2*i-1):
        print("*",end=" ")
    print()


