l = [4, 5, 1, 2, 1, 4, 5]

for i in l:
    count=0
    for j in l:
        if i==j :
            count+=1
    if count==1:
        print(i)
        break
