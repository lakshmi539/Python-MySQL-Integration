#9. Hollow Pyramid pattern in Python
n=int(input("Enter rows:"))
for i in range(n):
    print(" " * (n - i - 1), end="")
    for j in range(i + 1):
        if i == n - 1:
            print("*", end=" ")
        elif j == 0 or j == i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

