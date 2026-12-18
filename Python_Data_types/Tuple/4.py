"""4. Write a program to convert a tuple into a list and remove duplicate elements. """
t=(1,2,3,4,6,6,7,7,5,5)
l=list(t)
s=[]
for i in l:
    if i not in s:
        s.append(i)
print(s)



