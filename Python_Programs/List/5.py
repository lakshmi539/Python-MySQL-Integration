"""5. Write a program to merge two sorted lists into a single sorted list. """
l1=[1,5,3,7,9]
l2=[3,4,2,9,0]
l1.sort()
l2.sort()
l3=[]
l3=l1+l2
l3.sort()
print(l3)