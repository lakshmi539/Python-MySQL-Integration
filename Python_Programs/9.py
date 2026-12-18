"""Write a program to check whether a string is a palindrome without using
    slicing. """
n1=input("Enter string:")
n=n1.lower()
st=0
en=len(n)-1
p=True
while st<en:
    if n[st]!=n[en]:
        p=False
        break
    st+=1
    en-=1
if p:
        print("Palindrome")
else:
        print("Not Palindrome")


