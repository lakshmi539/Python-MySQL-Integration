"""5. Write a program to remove a key from a dictionary without using the pop()
method. """
d = {"a": 10, "b": 20, "c": 30, "d": 40}
k="c"
if k in d:
    del d[k]
print(d)


