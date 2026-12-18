#4. Write a program to check whether two strings are anagrams.
ss1=input("Enter string 1:")
ss2=input("Enter string 2:")
s1=ss1.lower()
s2=ss2.lower()
flag=True
if len(s1)==len(s2):
    for i in s1:
        c=0
        c1=0
        for j in s1:
            if i==j:
                c+=1
        for j in s2:
            if i==j:
                c1+=1
        if c!=c1:
            flag=False
            break

else:
    flag=False
if flag:
    print("Anagram")
else:
    print("Not Anagram")