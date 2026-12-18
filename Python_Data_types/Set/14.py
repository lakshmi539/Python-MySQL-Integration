"""14. Write a program to check whether two sets contain exactly the same elements."""
s1 = {1, 2}
s2 = {1, 2}

same = True

for i in s1:
    if i not in s2:
        same = False
        break

if same:
    print("Same elements")
else:
    print("Not same elements")

