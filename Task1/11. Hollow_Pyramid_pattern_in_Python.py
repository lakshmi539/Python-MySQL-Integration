#11. Hollow Pyramid pattern in Python
n=int(input("Enter rows:"))
for i in range(n):
    print(" " * (n - i - 1), end="")
    for j in range(i + 1):
        if j == 0 or j == i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
for i in range(n-1,0,-1):
    print(" " * (n-i), end="")
    for j in range(i+1):
        if j == 0 or j == i-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

