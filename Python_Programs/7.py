"""Write a program to replace all occurrences of a given word with another word
in a sentence without using the replace() method."""
n=input("Enter sentence:")
n1=n.split()
rep=input("Enter the word to replace:")
new=input("Enter the word to replace with:")
for i in range(len(n1)):
    if n1[i]==rep:
        n1[i]=new
print(" ".join(n1))
