"""7. Write a program to sort a dictionary by its values. """
d = {"a": 50, "b": 30, "c": 10, "d": 40}
values=list(d.values())
for i in range(len(values)):
    for j in range(i+1,len(values)):
        if values[i]>values[j]:
            temp=values[i+1]
            values[i+1]=values[j]
            values[j]=temp
print(values)


