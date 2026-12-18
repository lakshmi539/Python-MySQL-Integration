"""4. Write a program to find the symmetric difference without using the
symmetric_difference() method."""
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}
s=set()
for i in s1:
    if i not in s2:
        s.add(i)
for i in s2:
    if i not in s1:
        s.add(i)
print(s)


