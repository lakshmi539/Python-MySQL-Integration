"""12. Write a program to remove all elements from a set one by one. """
s = {1, 2, 3, 4, 5}
while s:
    i=next(iter(s))
    s.remove(i)
print(s)


