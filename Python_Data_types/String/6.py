""" 6.Write a program to count the number of uppercase and lowercase letters in a
string. """
s=input("Enter string:")
u=l=0
for i in s:
    if i!=" ":
        if i.isupper():
            u+=1
        else:
            l+=1
print("Uppercase:",u)
print("Lowercase:",l)




