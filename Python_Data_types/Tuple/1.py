"""1. Write a program to count the frequency of each element in a tuple. """
from itertools import count

t=(1,3,2,1,1,2,5,3,4,5,6,6,7,7,7)
seen=set(t)
print(seen)
for i in   seen:
    if i  in seen:
        print(i,t.count(i))
