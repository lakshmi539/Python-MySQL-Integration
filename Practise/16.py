import math
l = [2, 2, 1, 1, 1, 2, 2]
n=len(l)
m=n/2
seen=[]
f=math.ceil(m)

for i in range(n):
    count=0
    for j in range(n):
        if l[i]==l[j]:
            count+=1
    if count>=f:
        print(l[i])
        break




