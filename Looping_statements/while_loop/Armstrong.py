num=int(input("Enter the number:"))
temp=num
sum=0
digit=0
while num>0:
    digit=num%10
    sum+=digit**3
    num=num//10
if sum==temp:
    print("Armstrong number")
else:
    print("Not Armstrong number")