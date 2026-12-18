l1 = [10, 5, 20, 8, 20, 15, 10]
seen=[]
for i in l1:
    if i not in seen:
        seen.append(i)
print(seen)
l=0
s=0
for i in seen:
    if i>l:
        s=l
        l=i
    elif i>s:
        s=i
print(l,s)

