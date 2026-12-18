#10.  Hollow Inverted Pyramid Pattern in Python
n=int(input("Enter rows:"))
for i in range(n,0,-1):
    print(" " * (n-i), end="")
    for j in range(i):
        if i == n:
            print("*", end=" ")
        elif j == 0 or j == i-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


