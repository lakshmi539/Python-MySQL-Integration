"""4. Write a program to count the number of even and odd numbers in a list."""
l=[1,2,3,4,5,6,7,8]
odd=0
even=0
for i in l:
    if i %2==0:
        even+=1
    else:
        odd+=1
print("Odd:",odd)
print("Even:",even)

