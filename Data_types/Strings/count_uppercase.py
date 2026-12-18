#Program to count the number of uppercase letters
s=input("Enter string:")
c=0
l=0
for i in s:
    if i.isupper():
        c+=1
    elif i.islower():
        l+=1
print("No of uppercase letters:",c)
print("No of lowercase letters:",l)