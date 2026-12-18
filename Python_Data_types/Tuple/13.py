"""13. Write a program to convert a tuple into a list, sort it, and convert it back into
a tuple. """
t=(1,2,1,4,3,8,2,5,6)
l=list(t)
l.sort()
t=tuple(l)
print(t)



