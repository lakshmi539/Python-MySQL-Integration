l = [1, 2, 3, 1, 1, 1, 1]
k = 3
lo = 0
r=[]
for i in range(len(l)):
    t=0
    for j in range(i,len(l)):
        t+=l[j]

        if t==k:
            le=len(l[i:j+1])
            if le>lo:
                lo=le
                r = l[i:j + 1]

print(r)