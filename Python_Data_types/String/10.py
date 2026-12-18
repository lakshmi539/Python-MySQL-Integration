"""10. Write a program to find the word with the maximum number of characters in
a sentence"""
s=input("Enter sentence:")
l=s.split()
c=0
for i in l:
    if len(i)>c:
        c=len(i)
        word=i
print(word)


