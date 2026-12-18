"""8.. Write a program to count the number of keys and values in a nested
dictionary. """
d = {
    "a": {"x": 1, "y": 2},
    "b": {"p": 3, "q": 4}
}
k=0
v=0
for i in d:
    k+=1
    for j in d[i]:
        k+=1
        v+=1
print("Number of keys:",k)
print("Number of values:",v)

