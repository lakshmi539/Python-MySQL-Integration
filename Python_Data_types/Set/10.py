"""10. Write a program to find the common elements among three sets. """
s1 = {1, 2, 3, 4}
s2 = {2, 3, 4, 5}
s3 = {3, 4, 6}
common=set()
for i in s1:
    if i in s2 and i in s3:
        common.add(i)
print(common)


