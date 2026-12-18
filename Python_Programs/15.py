""". Write a program to determine whether one string is a rotation of another
string. """
s1=input("Enter string1:")
s2=input("Enter string1:")

if len(s1)==len(s2) and s2 in s1+s1:
    print("Rotation")
else:
    print("Not rotation")