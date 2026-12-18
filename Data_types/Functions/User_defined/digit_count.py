def length(num):
    l=0
    while(num!=0):
        l+=1
        num=num//10
    return l
n=int(input("Enter the number:"))
print("Length of the number is:",length(n))