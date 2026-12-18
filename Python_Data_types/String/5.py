"""5. Write a program to determine whether two strings are isomorphic."""
s1=input("Enter string 1:")
s2=input("Enter string 2:")
d={}
d2={}
iso=True
for i in range(len(s1)):
    if  s1[i] in d:
        if d[s1[i]]!=s2[i]:
            iso=False
            break
    else:
        if s2[i] in d2:
            iso=False
            break
        d[s1[i]] = s2[i]
        d2[s2[i]] = s1[i]
if iso:
    print("Isomorphic")
else:
    print("Not isomorphic")


