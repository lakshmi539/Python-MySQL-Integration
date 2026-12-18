"""2.Write a program to merge two tuples without using the + operator. """
t1=(1,2,3,4,5)
t2=(6,7,8,9)
l1=[]
for i in t1:
    l1.append(i)
for i in t2:
    l1.append(i)
t3=tuple(l1)
print(t3)
