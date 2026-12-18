"""9. Write a program to print all words in a sentence that start with a vowel"""
s=input("Enter sentence:")
l=s.split()
for i in l:
    if i[0] in "AEIOUaeiou":
        print(i)
