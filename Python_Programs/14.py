"""14. Write a program to find the longest palindromic substring in a given string."""
n=input("Enter string:")
long=""
for i in range(len(n)):
    for j in range(i,len(n)):
        sub=n[i:j+1]
        p=True
        st=0
        end=len(sub)-1
        while st<end:
            if sub[st]!=sub[end]:
                p=False
                break
            st+=1
            end-=1
        if p:
            if len(sub)>len(long):
                long=sub
print(long)