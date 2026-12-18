""" 13.Write a program to find the first non-repeating character in a string using a
dictionary."""
n=input("Enter string:")
count={}
for i in n:
    if i not in count:
        count[i]=1
    else:
        count[i]+=1
for i in n:
    if count[i]==1:
        print("First non-repeating character:",i)
        break

