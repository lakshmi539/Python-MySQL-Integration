n=int(input("Enter limit:"))
a=0
b=1
print("Fibinocci Series")
for i in range(n):
    print(a,end=" ")
    sum=a+b
    a=b
    b=sum
