"""11. Write a program to add multiple elements to a set without using the update()
method. """
s = {1, 2, 3}
l = [4, 5, 6, 7]

for i in l:
    s.add(i)

print(s)


