"""3.Write a program to find the largest and smallest elements in a list without
using max() and min()."""
l1=[2,3,4,5,6,7,8,10]
l=0
s=l1[0]
for i in l1:
    if i >l:
        l=i
    elif i<s:
        s=i
print("Largest:",l)
print("Smallest:",s)

