""" Write a program to group a list of strings into anagram groups."""
l=["ate","tea","cat","tac","bat"]
d={}
for i in l:
    word="".join(sorted(i))
    if word in d:
        d[word].append(i)
    else:
        d[word]=[i]
print(d)