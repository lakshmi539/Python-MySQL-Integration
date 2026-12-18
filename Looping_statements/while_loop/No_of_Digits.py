n=int(input("Enter the Number:"))
c=0
while n>0:
    n//=10
    c+=1
print("Total digits:",c)