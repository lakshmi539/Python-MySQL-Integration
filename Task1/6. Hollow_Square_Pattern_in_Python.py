#6. Hollow Square Pattern in Python
s1=int(input("Enter side1:"))
s2=int(input("Enter side2:"))
for i in range(s1):
    for j in range(s2):
        if i==0 or i == s1-1 or j==0 or j==s2-1:
            print("*",end="")
        else:
            print(" ",end="")
    print()




