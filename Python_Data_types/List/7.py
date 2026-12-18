"""7. Write a program to split a list into two equal halves. """
l=[1,2,3,4,5,5]
first=[]
second=[]
if len(l)%2!=0:
    print("Cannot split!")
else:
    mid=len(l)//2
    first=l[:mid]
    second=l[mid:]
print(first)
print(second)

