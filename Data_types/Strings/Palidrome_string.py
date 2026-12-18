#Program to find whether a string is palidrome
s="malayalam"
rev=s[::-1]
if s==rev:
    print("Palindrome")
else:
    print("Not Palindrome")

rev=""
for i in s:
    rev=i+rev
if s==rev:
    print("Palindrome")
else:
    print("Not Palindrome")