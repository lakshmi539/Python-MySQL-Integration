"""6. Write a program to check whether one set is a subset of another."""
s1 = {1, 2}
s2 = {1, 2, 3, 4}

flag = True
for i in s1:
    if i not in s2:
        flag = False
        break

if flag:
    print("s1 is a subset of s2")
else:
    print("s1 is not a subset of s2")

    