"""14. Write a program to print all keys whose values are greater than a given
number."""
d={"a":2,"b":2,"c":4,"d":5}
n=3
for i in d:
    if d[i]>n:
        print(d[i])


