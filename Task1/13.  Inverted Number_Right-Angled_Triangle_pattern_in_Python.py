#13.  Inverted Number Right-Angled Triangle pattern in Python
row=int(input("Enter no of rows:"))
for i in range(row,0,-1):
    for j in range(1,i+1):
        print(j,end="")
    print()


