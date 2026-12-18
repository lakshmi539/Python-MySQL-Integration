"""2. Write a program to find the key with the highest value. """
d={"a":1,"b":2,"c":3,"d":5,"e":1}
h=0
for i in d:
    if d[i]>h:
        h=d[i]
print(h)


