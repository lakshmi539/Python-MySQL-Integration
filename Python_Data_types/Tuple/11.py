"""12. Write a program to count the occurrence of a given element in a tuple without
using the count() method."""
t=(1,2,2,3,4)
k=2
count=0
for i in t:
    if i ==k:
        count+=1
    else:
        pass
print(count)
