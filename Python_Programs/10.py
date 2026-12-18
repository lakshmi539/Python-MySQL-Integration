"""10. Write a program to capitalize the first letter of each word without using the
title() method. """
n1=input("Enter the sentence:")
n=n1.split()
new=""
nw=[]
for i in n:
    new=i[0].upper()+i[1:]
    nw.append(new)
print(" ".join(nw))