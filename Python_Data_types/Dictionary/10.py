"""10. Write a program to count the number of occurrences of each character in a
string using a dictionary. """
s="Hello"
d={}
for i in s:
    d[i]=s.count(i)
print(d)


