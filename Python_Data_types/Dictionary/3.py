"""3. Write a program to count the frequency of each word in a sentence using a
dictionary."""
s="The roses are red The skies are blue"
l=s.split()
d={}
for i in l:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)
