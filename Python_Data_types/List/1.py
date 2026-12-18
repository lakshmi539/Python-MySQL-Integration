"""1. Write a program to find the missing number from a list containing numbers
from 1 to N."""
l=[1,2,3,4,5,6,7,9]
sum=0
for i in l:
    sum+=i
n=len(l)+1
expected=0
for i in range(1,n+1):
    expected+=i
missing_no=expected-sum
print(missing_no)

