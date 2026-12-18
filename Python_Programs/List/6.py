"""6. Write a program to rotate a list to the left by k positions. """
l = [1, 2, 3, 4, 5]
k = 2

l = l[k:] + l[:k]

print(l)