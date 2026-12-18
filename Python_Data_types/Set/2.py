"""2. Write a program to find the intersection of two sets without using the
intersection() method."""
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}
for i in s1:
    for j in s2:
        if i==j:
            print(i)



