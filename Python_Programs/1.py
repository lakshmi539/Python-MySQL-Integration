"""1. Write a program to count the number of vowels, consonants, digits, spaces,
and special characters in a given string. """
n=input("Enter the string:")
v=0
c=0
d=0
s=0
ch=0
for i in n:
    if i in "aeiouAEIOU":
        v+=1
    elif i == " ":
        s+=1
    elif i in "1234567890":
        d+=1
    elif i in "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ":
        c+=1
    else:
        ch += 1
print("Vowels:",v)
print("Consonants:",c)
print("Digits:",d)
print("Spaces:",s)
print("Special Characters:",ch)



