"""13. Write a program to update the value of a key only if the key exists in the
dictionary."""
k="a"
d={"a":2,"b":2,"c":4,"d":5}
if k in d:
    d[k]+=1
print(d)
