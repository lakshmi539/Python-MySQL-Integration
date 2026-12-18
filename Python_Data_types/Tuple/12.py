"""12. Write a program to find all duplicate elements in a tuple.
"""
t=(1,2,2,3,3,4,1,5)
seen=[]
t1=[]
for i in t:
    if i not in seen:
        seen.append(i)
    else:
        t1.append(i)
print(t1)


