#common element
l1=[1,2,3,4,5,7]
l2=[5,6,7,8,1,2,4,1,9]
newlist=[]
for i in l1:
    for j in l2:
        if i==j and i not in newlist:
            newlist.append(i)
print(newlist)
