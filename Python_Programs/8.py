"""8. Write a program to find the longest word in a sentence. """
n=input("Enter the sentence:")
n1=n.split()
length=""
for i in range(len(n1)):
    if len(n1[i])>len(length):
        length=n1[i]
print(length)
