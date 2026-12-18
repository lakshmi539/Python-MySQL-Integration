"""7. Write a program to check whether two sets are disjoint."""
s1 = {1, 2}
s2 = {1, 2, 3, 4}
d=True
for i in s1:
    if i  in s2:
        d=False
        break
if d:
    print("Disjoint")
else:
    print("Not disjoint")

    