"""5. Write a program to create a new list containing only the duplicate elements
from a given list."""
l1=[1,2,2,3,4,4,5]
l2=[]
l3=[]
for i in l1:
    if i not in l2:
        l2.append(i)
    else:
        l3.append(i)
print(l3)


