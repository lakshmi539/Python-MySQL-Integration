"""6. Write a program to sort a dictionary by its keys."""
d = {"a": 50, "b": 30, "c": 10, "d": 40}
keys=list(d.keys())
for i in range(len(keys)):
    for j in range(i+1,len(keys)):
        if keys[i]>keys[j]:
            temp=keys[i+1]
            keys[i+1]=keys[j]
            keys[j]=temp
print(keys)


