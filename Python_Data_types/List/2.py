"""2. Write a program to find the intersection of two lists without using sets. """
l1=[1,2,3,4,5,6,7,8]
l2=[6,7,8,9]
for i in l1:
    for j in l2:
        if i==j:
            print(j)

            