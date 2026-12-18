"""3. Write a program to remove all duplicate words from a sentence while
maintaining their original order."""
s=input('Enter string:')
l1=s.split()
l2=[]
for i in l1:
    if i not in l2:
            l2.append(i)
    else:
            pass
print(" ".join(l2))