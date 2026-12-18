#7. Hollow Right-Angled Triangle in Python
row=int(input("Enter rows:"))
for i in range(1,row+1):
    for j in range(i):
        if j == 0 or j == i - 1 or i == row:
            print('*', end="")
        else:
             print(" ",end="")

    print()

