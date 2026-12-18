"""5. Write a program to find the index of a given element without using the index()
method."""
from operator import index

t=(1,2,3,4,5)
target=int(input("Enter target:"))
for i in range(len(t)):
    if t[i] ==target:
        print("Index:",i)




        