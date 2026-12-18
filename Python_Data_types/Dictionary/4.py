"""4. Write a program to merge two dictionaries. If a key exists in both, add their
values. """
d1 = {"a": 10, "b": 20, "c": 30}
d2 = {"b": 5, "c": 15, "d": 40}

d = d1.copy()

for i in d2:
    if i in d:
        d[i] += d2[i]
    else:
        d[i] = d2[i]

print(d)

