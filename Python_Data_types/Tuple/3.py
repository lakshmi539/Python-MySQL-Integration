"""3.Write a program to find the maximum and minimum elements in a tuple."""
t=(1,2,3,4,5)
l=0
s=t[0]
for i in t:
    if i>l:
        l=i
    if i<s:
        s=i
print("Maximum:", l)
print("Minimum:", s)

