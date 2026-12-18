"""9. Write a program to create a dictionary from two lists (one containing keys
and the other values. """
l=["a","b","c","d"]
l1=[1,2,3,4]
d={}
for i in range(len(l)):
    d[l[i]]=l1[i]
print(d)



