"""2. Write a program to reverse each word in a sentence without changing the
order of the words."""
n=input("Enter the sentence:")
sentence=n.split()
rev=""
new=""
for i in sentence:
    rev=i[::-1]
    new=new+rev+" "
print(new)


