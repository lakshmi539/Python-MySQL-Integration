"""9.Write a program to check whether two tuples contain the same elements
regardless of order."""
t = (1, 2, 3, 4, 5)
t1 = (5, 4, 3, 2, 1)
common = True
if len(t) != len(t1):
    common = False
else:
    for i in t:
        if t.count(i) != t1.count(i):
            common = False
            break
if common:
    print("Same elements")
else:
    print("Not same elements")


