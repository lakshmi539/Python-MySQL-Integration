#Harshad Number
num=(input("Enter the number:"))
sum=0
for i in num:
    sum+=int(i)
if int(num)%sum==0:
    print(f"{num} is a Harshad Number")
else:
    print(f"{num} is not a Harshad Number")
