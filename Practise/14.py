l = [1, 3, 5, 2, 2]

l1=l2=[]
for i in range(len(l)):
     sum = 0
     s = 0
     l1=l[:i]
     l2 = l[i + 1:]
     for j in l1:
         sum+=j
     for j in l2:
         s+=j
     if sum==s:
         print("Index:", i)
         print("Left:", l1)
         print("Right:", l2)