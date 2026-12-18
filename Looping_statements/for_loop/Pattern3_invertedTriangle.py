row=int(input("Enter rows:"))
for i in range(row,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()