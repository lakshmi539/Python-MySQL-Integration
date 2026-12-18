#3.Pyramid_pattern_in_Python
n=int(input("Enter no of rows: "))
for i in range(1,n+1):
    print(" "*(n-i)*2,end="")
    for j in range(2*i-1):
        print("*",end=" ")
    print()

