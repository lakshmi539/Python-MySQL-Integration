"""8.Write a program to remove all negative numbers from a list."""
l=[-1,2,3,-6,-7,8,9,-3]
l2=[]
for i in l:
    if i>=0:
        l2.append(i)

print(l2)