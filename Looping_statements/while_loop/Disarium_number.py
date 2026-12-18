num=int(input("Enter number:"))
temp=num
digit=0
sum=0
pos=len(str(num))
while temp>0:
    digit=temp%10
    sum+=digit**pos
    pos=pos-1
    temp//=10
if sum==num:
    print("Disarium Number")
else:
    print("Not Disarium Number")


