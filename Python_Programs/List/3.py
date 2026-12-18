"""3 Write a program to separate even and odd numbers into two different lists. """
l=[1,2,3,4,5,7]
l1=[]
l2=[]
for i in l:
    if i%2==0:
        l1.append(i)
    else:
        l2.append(i)
print("Even:",l1)
print("Odd:",l2)