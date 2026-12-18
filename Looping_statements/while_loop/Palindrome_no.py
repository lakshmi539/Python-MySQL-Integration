num=int(input("Enter the number:"))
temp=num
rev=0
digit=0
if num>0:
    while num>0:
        digit=num%10
        rev=rev*10+digit
        num=num//10
if temp==rev:
    print("Palindrome")
else:
    print("Not Palindrome")