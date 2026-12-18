"""15. Write a program to check whether two dictionaries are equal."""
d={"a":2,"b":2,"c":4,"d":5}
d1={"a":2,"b":2,"c":6,"d":5}
Same=False
for i in d:
    if i not in d1 or d[i]!=d1[i]:

        Same=False
        break
if Same == True:
    print("Equal Dictionary")
else:
    print("Not Equal")
