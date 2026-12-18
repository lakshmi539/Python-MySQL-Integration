l1=[1,2,3,3,4,5,6,6]
new=[]
dup=[]
for i in l1:
    if i not in new:
        new.append(i)
    else:
        dup.append(i)
print(dup)
