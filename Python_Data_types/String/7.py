"""7. Write a program to remove all spaces from a string without using the replace()
method."""
s = input("Enter string: ")
r = ""
for i in s:
    if i != " ":
        r = r + i
print(r)

