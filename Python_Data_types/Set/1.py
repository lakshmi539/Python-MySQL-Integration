"""1. Write a program to find the union of two sets without using the union()
method. """
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}
s=s1.copy()
for i in s2:
    s.add(i)
print(s)



