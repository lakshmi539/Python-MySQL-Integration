"""6. Write a program to swap the first and last elements of a list."""
l1=[1,2,3,4]
l=len(l1)
temp=l1[0]
l1[0]=l1[len(l1)-1]
l1[len(l1)-1]=temp
print(l1)

